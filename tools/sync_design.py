#!/usr/bin/env python3
"""One-way design document sync with provenance and protection for local edits."""
import argparse
import hashlib
import html
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote, unquote, urlsplit

SOURCE = 'output/26_协同平台一页纸_架构与待讨论问题.html'
TARGET = 'docs/design/26_协同平台一页纸_架构与待讨论问题.html'
MANIFEST = 'docs/design/SOURCE.json'
REFERENCES = 'docs/design/references'
# Only this self-contained generated blueprint is an offline HTML dependency.
# Other assets require an explicit rule; do not recursively mirror the research repo.
HTML_REFERENCES = {'docs/topics/项目规范与PMP管家/17_teambuddy共创与建设台账.html'}
HREF = re.compile(r'(\bhref\s*=\s*[\"\x27])([^\"\x27]+)([\"\x27])', re.I)
MDLINK = re.compile(r'(\]\()([^\)]+)(\))')


class SyncError(Exception):
    pass


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe(root, rel):
    root = Path(root).resolve()
    path = root / rel
    if Path(rel).is_absolute() or '..' in Path(rel).parts or '\\' in rel or ':' in rel:
        raise SyncError('Unsafe path')
    if not path.resolve().is_relative_to(root):
        raise SyncError('Path escapes root')
    for p in [path, *path.parents]:
        if p == root: break
        if p.is_symlink() or (hasattr(p, 'is_junction') and p.is_junction()):
            raise SyncError('Linked sync target is not supported')
    return path


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=path.parent, prefix='.design-')
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
    finally:
        if os.path.exists(name): os.unlink(name)


def git(root, *args):
    result = subprocess.run(['git', '-c', 'safe.directory=' + str(root).replace('\\', '/'), '-C', str(root), *args], capture_output=True)
    if result.returncode: raise SyncError('Source Git metadata is unavailable')
    return result.stdout


def source_remote(root):
    value = git(root, 'remote', 'get-url', 'origin').decode().strip()
    if value.startswith('git@gitee.com:'):
        value = 'https://gitee.com/' + value.split(':', 1)[1]
    value = value.removesuffix('.git')
    parsed = urlsplit(value)
    if parsed.scheme != 'https' or parsed.username or parsed.password or parsed.query:
        raise SyncError('Use a credential-free HTTPS source URL')
    return value


def source_rel(root, source_file, href):
    u = urlsplit(href)
    if u.scheme or u.netloc or not u.path: return None
    resolved = (source_file.parent / unquote(u.path)).resolve()
    if not resolved.is_relative_to(root) or not resolved.is_file():
        raise SyncError('Missing or outside source reference: ' + href)
    return resolved.relative_to(root).as_posix(), u.fragment


def prepare(source_root):
    root = Path(source_root).resolve()
    commit = git(root, 'rev-parse', 'HEAD').decode().strip()
    remote = source_remote(root)
    html_path = safe(root, SOURCE)
    raw = html_path.read_bytes()
    inputs = {SOURCE: raw}
    outputs = {}

    def url_for(rel, anchor=''):
        git(root, 'cat-file', '-e', commit + ':' + rel)
        return remote + '/blob/' + commit + '/' + quote(rel, safe='/') + ('#' + anchor if anchor else '')

    def html_link(m):
        ref = source_rel(root, html_path, m.group(2))
        if ref is None: return m.group(0)
        rel, anchor = ref
        if not rel.endswith('.md') and rel not in HTML_REFERENCES:
            raise SyncError('New local asset type needs an explicit sync rule: ' + rel)
        source = safe(root, rel)
        content = source.read_bytes()
        inputs[rel] = content
        # Keep direct explanatory references offline. Their further history links point
        # to immutable source revisions, rather than copying the entire research repo.
        def nested_link(match):
            nested = source_rel(root, source, match.group(2).strip('<>'))
            if nested is None: return match.group(0)
            return match.group(1) + url_for(*nested) + match.group(3)
        if rel in HTML_REFERENCES:
            def nested_html_link(match):
                nested = source_rel(root, source, html.unescape(match.group(2)))
                if nested is None: return match.group(0)
                return match.group(1) + html.escape(url_for(*nested), quote=True) + match.group(3)
            generated = HREF.sub(nested_html_link, content.decode('utf-8-sig'))
            generated += ('\n<!-- Reading copy from ' + url_for(rel)
                          + '; edit the source, then run sync_design.py. -->\n')
        else:
            generated = ('> 本文是26号阅读副本的来源摘存，维护与进一步引用回到[研究源]('
                         + url_for(rel) + ')；不在此副本独立修订。\n\n'
                         + MDLINK.sub(nested_link, content.decode('utf-8-sig')))
        out = REFERENCES + '/' + rel
        outputs[out] = generated.encode('utf-8')
        replacement = 'references/' + rel + ('#' + anchor if anchor else '')
        return m.group(1) + replacement + m.group(3)

    rendered = HREF.sub(html_link, raw.decode('utf-8-sig'))
    provenance = ('\n<!-- Generated from ' + remote + ' @ ' + commit + '; edit the source, then run sync_design.py. -->\n')
    outputs[TARGET] = (rendered + provenance).encode('utf-8')
    dirty = []
    for rel, data in inputs.items():
        if git(root, 'show', commit + ':' + rel).replace(b'\r\n', b'\n') != data.replace(b'\r\n', b'\n'):
            dirty.append(rel)
    if dirty:
        raise SyncError('Commit design source changes before sync: ' + ', '.join(dirty))
    manifest = {'schema': 'design-mirror/v1', 'source_repository': remote, 'source_commit': commit,
                'source_entry': SOURCE, 'target_entry': TARGET,
                'source_files': {p: digest(v) for p, v in sorted(inputs.items())},
                'generated_files': {p: digest(v) for p, v in sorted(outputs.items())},
                'policy': 'source_only; direct references offline, deeper history pinned to source Git; no background sync'}
    return manifest, outputs


def obsolete_reference_paths(target, obsolete, allow_missing=False):
    """Preflight only manifest-owned, unchanged files inside the reference tree."""
    reference_root = safe(target, REFERENCES)
    paths = []
    for name, expected in obsolete.items():
        path = safe(target, name)
        if path == reference_root or not path.is_relative_to(reference_root):
            raise SyncError('Obsolete reference is outside the reading-copy directory: ' + name)
        if not path.exists() and allow_missing:
            continue  # A journal-authorized deletion may have completed before interruption.
        if not path.is_file() or digest(path.read_bytes()) != expected:
            raise SyncError('Obsolete reference changed locally; preserve and reconcile: ' + name)
        paths.append((name, expected))
    return paths


def remove_obsolete_references(target, obsolete):
    # Recheck immediately before each unlink: a change after the initial preflight
    # must retain the journal and the independent edit, rather than silently remove it.
    for name, expected in obsolete_reference_paths(target, obsolete, allow_missing=True):
        obsolete_reference_paths(target, {name: expected})
        safe(target, name).unlink()


def run(source_root, target_root, check=False, resume=False, prune_obsolete_references=False):
    if check and resume:
        raise SyncError('Check cannot resume or modify an interrupted sync')
    target = Path(target_root).resolve()
    manifest_path = safe(target, MANIFEST)
    journal = safe(target, 'docs/design/SYNC_PENDING.json')
    old = json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else None
    if journal.exists():
        if not resume:
            raise SyncError('Interrupted sync exists; inspect and run resume')
        pending = json.loads(journal.read_text(encoding='utf-8'))
        current, outputs = prepare(source_root)
        wanted = pending['next_manifest']
        if current['source_files'] != wanted['source_files'] or current['generated_files'] != wanted['generated_files']:
            raise SyncError('Source changed since interruption; reconcile without overwriting the partial copy')
        before = (pending.get('previous_manifest') or {}).get('generated_files', {})
        obsolete = {name: before[name] for name in before.keys() - wanted['generated_files'].keys()}
        if obsolete != pending.get('obsolete_references', {}):
            raise SyncError('Pending sync does not authorize this reference removal')
        obsolete_reference_paths(target, obsolete, allow_missing=True)
        for name, after_hash in wanted['generated_files'].items():
            p = safe(target, name)
            found = digest(p.read_bytes()) if p.exists() else None
            if found not in {after_hash, before.get(name)}:
                raise SyncError('Independent edit during interrupted sync: ' + name)
        for name, data in outputs.items(): atomic(safe(target, name), data)
        remove_obsolete_references(target, obsolete)
        atomic(manifest_path, (json.dumps(wanted, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
        journal.unlink()
        return {'status': 'resumed', 'source_commit': wanted['source_commit']}
    if resume:
        raise SyncError('No pending sync to resume')
    if old:
        for name, expected in old['generated_files'].items():
            p = safe(target, name)
            if not p.is_file() or digest(p.read_bytes()) != expected:
                raise SyncError('Reading copy changed locally; preserve and reconcile: ' + name)
    current, outputs = prepare(source_root)
    if check:
        if not old or old['source_files'] != current['source_files']:
            raise SyncError('Design source changed or mirror missing; sync required')
        return {'status': 'current', 'source_commit': old['source_commit'], 'files': len(old['generated_files'])}
    if old and old['source_files'] == current['source_files']:
        return {'status': 'unchanged', 'source_commit': old['source_commit']}
    obsolete = {name: value for name, value in (old or {}).get('generated_files', {}).items() if name not in outputs}
    if obsolete and not prune_obsolete_references:
        raise SyncError('Source dropped a reference; inspect and explicitly use --prune-obsolete-references')
    obsolete_reference_paths(target, obsolete)
    for name in outputs:
        p = safe(target, name)
        if p.exists() and (not old or name not in old['generated_files']):
            raise SyncError('Unowned target exists: ' + name)
    # Stage all bytes before changing the reading set. A retained journal makes an
    # interrupted multi-file update explicit; it is never reported as successful.
    atomic(journal, (json.dumps({'next_manifest': current, 'previous_manifest': old,
                                'obsolete_references': obsolete}, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    for name, data in outputs.items(): atomic(safe(target, name), data)
    remove_obsolete_references(target, obsolete)
    atomic(manifest_path, (json.dumps(current, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    journal.unlink()
    return {'status': 'synced', 'source_commit': current['source_commit'], 'files': len(outputs)}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['sync', 'check', 'resume'])
    p.add_argument('--source-root', required=True)
    p.add_argument('--target-root', required=True)
    p.add_argument('--prune-obsolete-references', action='store_true',
                   help='On sync, remove only unchanged references owned by the previous manifest; check never deletes')
    a = p.parse_args(argv)
    try:
        result = run(a.source_root, a.target_root, a.command == 'check', a.command == 'resume',
                     prune_obsolete_references=a.prune_obsolete_references)
        print(json.dumps(result, ensure_ascii=True))
        return 0
    except (OSError, ValueError, KeyError, SyncError) as e:
        print(json.dumps({'status': 'error', 'error': str(e)}, ensure_ascii=True))
        return 2


if __name__ == '__main__': sys.exit(main())
