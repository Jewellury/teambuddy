#!/usr/bin/env python3
"""Versioned, self-contained local method releases; no network or implicit Git writes."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import sys
import tempfile
import uuid


class ReleaseError(Exception):
    pass


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def safe_path(root, name):
    p = PurePosixPath(name)
    if not name or p.is_absolute() or '..' in p.parts or '\\' in name or ':' in name:
        raise ReleaseError('Unsafe relative path: ' + name)
    root = Path(root).resolve()
    result = root.joinpath(*p.parts)
    if not result.resolve().is_relative_to(root):
        raise ReleaseError('Path escapes root: ' + name)
    for part in [result, *result.parents]:
        if part == root:
            break
        if part.is_symlink() or (hasattr(part, 'is_junction') and part.is_junction()):
            raise ReleaseError('Links are not release files: ' + name)
    return result


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(prefix='.method-', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def package_staging(parent, prefix):
    # Published method files should inherit the project directory's access rules.
    # Windows mkdir(mode=0o700), used by mkdtemp, creates a private ACL that
    # survives rename and can hide the installed package from the project's AI.
    # Create a fresh unpredictable sibling; never alter ACLs on existing paths.
    candidate = parent / (prefix + uuid.uuid4().hex)
    candidate.mkdir(mode=0o777)  # Default inheritance / POSIX umask applies.
    return candidate


def encoded(data):
    return (json.dumps(data, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def skill_meta(path):
    text = path.read_text(encoding='utf-8-sig')
    m = re.match(r'^---\s*\n(.*?)\n---', text, re.S)
    if not m:
        raise ReleaseError('Missing frontmatter: ' + str(path))
    fields = {}
    for key in ['name', 'description']:
        hit = re.search(r'^' + key + r':\s*(.+)$', m.group(1), re.M)
        if not hit:
            raise ReleaseError('Missing skill ' + key)
        fields[key] = hit.group(1).strip().strip('"\'')
    if not re.fullmatch('[a-z0-9-]{1,64}', fields['name']):
        raise ReleaseError('Invalid skill name')
    return fields


def verify(package):
    package = Path(package).resolve()
    manifest = read_json(package / 'release.json')
    if manifest.get('schema') != 'team-method-release/v1':
        raise ReleaseError('Unknown release schema')
    if not re.fullmatch(r'\d+\.\d+\.\d+(?:-[a-z0-9.-]+)?', manifest['version']):
        raise ReleaseError('Invalid release version')
    declared = manifest['files']
    actual = {p.relative_to(package).as_posix() for p in package.rglob('*') if p.is_file()}
    if actual != set(declared) | {'release.json'}:
        raise ReleaseError('Package contains missing or unexpected files')
    for name, digest in declared.items():
        path = safe_path(package, name)
        if not path.is_file() or sha(path.read_bytes()) != digest:
            raise ReleaseError('Package hash mismatch: ' + name)
    if (package / 'VERSION').read_text(encoding='utf-8').strip() != manifest['version']:
        raise ReleaseError('VERSION mismatch')
    skills = sorted(p.parent.name for p in (package / 'skills').glob('*/SKILL.md'))
    if skills != sorted(manifest['skills']) or len(skills) != 10:
        raise ReleaseError('Expected ten declared skills')
    for name in skills:
        if skill_meta(package / 'skills' / name / 'SKILL.md')['name'] != name:
            raise ReleaseError('Skill folder/name mismatch')
    # Local Markdown dependencies must be in this package, not on the author's disk.
    for name in declared:
        if not name.endswith('.md'):
            continue
        path = package / name
        for link in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
            link = link.strip('<>').split('#')[0]
            if not link:
                continue
            if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', link):
                if not re.match(r'https?://', link, re.I):
                    raise ReleaseError('Nonportable URI dependency: ' + name + ' -> ' + link)
                continue
            from urllib.parse import unquote
            resolved = (path.parent / unquote(link)).resolve()
            if not resolved.is_relative_to(package) or not resolved.exists():
                raise ReleaseError('Missing package dependency: ' + name + ' -> ' + link)
    return manifest


def build(root, output):
    root, output = Path(root).resolve(), Path(output).resolve()
    if output.exists():
        raise ReleaseError('Output already exists; releases are immutable')
    config = read_json(root / 'release-spec.json')
    files = {}
    for item in config['include']:
        path = safe_path(root, item)
        if not path.exists():
            raise ReleaseError('Missing release input: ' + item)
        entries = sorted(path.rglob('*')) if path.is_dir() else [path]
        for p in entries:
            rel = p.relative_to(root).as_posix()
            safe_path(root, rel)
            if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc':
                files[rel] = p.read_bytes()
    version = files['VERSION'].decode().strip()
    skills = sorted(PurePosixPath(n).parts[1] for n in files if re.fullmatch(r'skills/[^/]+/SKILL.md', n))
    manifest = {'schema': 'team-method-release/v1', 'version': version,
                'skills': skills, 'files': {n: sha(b) for n, b in sorted(files.items())}}
    output.parent.mkdir(parents=True, exist_ok=True)
    temp = package_staging(output.parent, '.release-')
    try:
        for name, data in files.items():
            atomic(safe_path(temp, name), data)
        atomic(temp / 'release.json', encoded(manifest))
        verify(temp)
        os.replace(temp, output)
    finally:
        if temp.exists():
            shutil.rmtree(temp)  # exclusively created staging directory, never a caller-supplied target
    return {'status': 'built', 'version': version, 'files': len(files), 'path': str(output)}


def wrappers(package, version):
    result = {}
    for path in sorted((package / 'skills').glob('*/SKILL.md')):
        meta = skill_meta(path)
        rel = '../../../.team-governance/versions/' + version
        text = ('---\nname: ' + meta['name'] + '\ndescription: ' + json.dumps(meta['description'], ensure_ascii=False)
                + '\n---\n\n# 已安装的团队方法入口\n\n'
                + '版本：' + version + '。这是生成副本，修订回父项目维护源。\n\n'
                + '先阅读[完整方法](' + rel + '/skills/' + meta['name'] + '/SKILL.md)。'
                + '该链接所在版本包根就是 TOOL_ROOT；工具参数指向实际业务项目，不能把版本包当业务仓。'
                + '不因为调用Skill扩大操作授权。\n')
        result['.agents/skills/' + meta['name'] + '/SKILL.md'] = text.encode('utf-8')
    return result


def install(package, target, action='install', expected_digest=None):
    package, target = Path(package).resolve(), Path(target).resolve()
    manifest = verify(package)
    if expected_digest is not None and sha((package / 'release.json').read_bytes()) != expected_digest:
        raise ReleaseError('Release manifest differs from the pinned package')
    version = manifest['version']
    meta = safe_path(target, '.team-governance')
    adoption = meta / 'adoption.json'
    journal = meta / 'install-journal.json'
    lock = safe_path(target, '.local/method-install.lock')
    lock.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        raise ReleaseError('Install is locked; check its writer before recovery')
    os.close(fd)
    try:
        if journal.exists():
            raise ReleaseError('Interrupted install: run recover before proceeding')
        previous = read_json(adoption) if adoption.exists() else None
        generated = wrappers(package, version)
        old_files = previous.get('entry_hashes', {}) if previous else {}
        if previous:
            for name, digest in old_files.items():
                p = safe_path(target, name)
                if not p.is_file() or sha(p.read_bytes()) != digest:
                    raise ReleaseError('Installed entry was edited; preserve and reconcile: ' + name)
        for name in generated:
            p = safe_path(target, name)
            if p.exists() and name not in old_files:
                raise ReleaseError('Unowned discovery entry exists: ' + name)
        destination = safe_path(target, '.team-governance/versions/' + version)
        if destination.exists():
            if verify(destination) != manifest:
                raise ReleaseError('Same version has different content; bump VERSION')
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            temp = package_staging(destination.parent, '.install-')
            try:
                for name in [*manifest['files'], 'release.json']:
                    atomic(safe_path(temp, name), (package / name).read_bytes())
                if verify(temp) != manifest or (expected_digest is not None and
                        sha((temp / 'release.json').read_bytes()) != expected_digest):
                    raise ReleaseError('Release changed while copying to staging')
                os.replace(temp, destination)
            finally:
                if temp.exists():
                    shutil.rmtree(temp)
        if expected_digest is not None and sha((destination / 'release.json').read_bytes()) != expected_digest:
            raise ReleaseError('Installed release manifest differs from the pinned package')
        history = list(previous.get('history', [])) if previous else []
        history.append({'action': action, 'from_version': previous['version'] if previous else None, 'version': version})
        new = {'schema': 'team-method-adoption/v1', 'version': version,
               'source_package_sha256': sha((destination / 'release.json').read_bytes()),
               'entry_hashes': {n: sha(b) for n, b in generated.items()},
               'client_discovery': 'codex_repo_entries_installed_runtime_verification_required',
               'exceptions': previous.get('exceptions', []) if previous else [], 'history': history}
        changes = dict(generated)
        # Retire only previously owned, hash-verified discovery entries. Including
        # deletions in the journal makes renames/upgrades and rollbacks symmetric.
        for name in set(old_files) - set(generated):
            changes[name] = None
        changes['.team-governance/adoption.json'] = encoded(new)
        before = {n: safe_path(target, n).read_text(encoding='utf-8') if safe_path(target, n).exists() else None for n in changes}
        atomic(journal, encoded({'schema': 'method-install-journal/v1', 'before': before,
                                'after_hashes': {n: sha(b) if b is not None else None for n, b in changes.items()}}))
        try:
            for name, data in changes.items():
                if data is None:
                    safe_path(target, name).unlink()
                else:
                    atomic(safe_path(target, name), data)
            journal.unlink()
        except BaseException:
            # Leave the explicit journal for recovery; never pretend adoption completed.
            raise
        return {'status': action + 'ed', 'version': version, 'entries': len(generated), 'target': str(target)}
    finally:
        lock.unlink()


def recover(target):
    target = Path(target).resolve()
    if safe_path(target, '.local/method-install.lock').exists():
        raise ReleaseError('Writer lock exists; verify the writer has stopped first')
    journal = safe_path(target, '.team-governance/install-journal.json')
    state = read_json(journal)
    for name, old in state['before'].items():
        p = safe_path(target, name)
        digest = sha(p.read_bytes()) if p.exists() else None
        old_hash = sha(old.encode('utf-8')) if old is not None else None
        if digest not in {old_hash, state['after_hashes'][name]}:
            raise ReleaseError('Recovery found an independent edit: ' + name)
    for name, old in state['before'].items():
        p = safe_path(target, name)
        if old is None:
            if p.exists():
                p.unlink()
        else:
            atomic(p, old.encode('utf-8'))
    journal.unlink()
    return {'status': 'recovered_previous_adoption'}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    b = sub.add_parser('build'); b.add_argument('--root', required=True); b.add_argument('--output', required=True)
    v = sub.add_parser('verify'); v.add_argument('--package', required=True)
    i = sub.add_parser('install'); i.add_argument('--package', required=True); i.add_argument('--target', required=True)
    i.add_argument('--expect-package-sha256')
    r = sub.add_parser('rollback'); r.add_argument('--target', required=True); r.add_argument('--version', required=True)
    r = sub.add_parser('recover'); r.add_argument('--target', required=True)
    a = p.parse_args(argv)
    try:
        if a.command == 'build': result = build(a.root, a.output)
        elif a.command == 'verify': result = {'status': 'verified', **verify(a.package)}
        elif a.command == 'install': result = install(a.package, a.target, expected_digest=a.expect_package_sha256)
        elif a.command == 'recover': result = recover(a.target)
        else:
            path = safe_path(Path(a.target), '.team-governance/versions/' + a.version)
            result = install(path, a.target, 'rollback')
        print(json.dumps(result, ensure_ascii=True))
        return 0
    except (ReleaseError, OSError, ValueError, KeyError) as e:
        print(json.dumps({'status': 'error', 'error': str(e)}, ensure_ascii=True))
        return 2


if __name__ == '__main__':
    sys.exit(main())
