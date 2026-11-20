#!/usr/bin/env python3
"""Preview or install a local, fail-closed pre-commit gate. Never stages files."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shlex
import stat
import subprocess
import sys


class HookError(Exception):
    pass


# This fixed program is embedded in the hook, so no repository code runs before
# adoption and every installed package file have been checked. -I protects this
# bootstrap from Python environment injection; the checked CLI needs sibling imports.
BOOTSTRAP = r'''
import hashlib, json, os, pathlib, re, stat, subprocess, sys

def safe(root, name):
    p = pathlib.PurePosixPath(name)
    if not name or p.is_absolute() or '..' in p.parts or '\\' in name or ':' in name:
        raise ValueError('Unsafe relative path: ' + name)
    result = root.joinpath(*p.parts)
    for item in [result, *result.parents]:
        if item == root:
            break
        try:
            info = item.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, 'st_file_attributes', 0) & 1024:
            raise ValueError('Linked path is not allowed: ' + str(item))
    if not result.resolve().is_relative_to(root):
        raise ValueError('Path escapes repository: ' + name)
    return result

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

try:
    mode, root_arg, profile = sys.argv[1:]
    root = pathlib.Path(root_arg).resolve()
    if not safe(root, '.git').is_dir():
        raise ValueError('Only the primary standalone checkout is supported')
    if mode == 'gate':
        for name in ['.git/team-governance-hook.lock', '.git/team-governance-hook-install.json']:
            if safe(root, name).exists():
                raise ValueError('Hook installation is active or incomplete: ' + name)
    profile_path = safe(root, profile)
    if not profile_path.is_file():
        raise ValueError('Missing profile: ' + profile)
    adoption_path = safe(root, '.team-governance/adoption.json')
    adoption = read(adoption_path)
    if adoption.get('schema') != 'team-method-adoption/v1':
        raise ValueError('Unknown adoption schema')
    version = adoption.get('version', '')
    if not isinstance(version, str) or not re.fullmatch(r'\d+\.\d+\.\d+(?:-[a-z0-9.-]+)?', version):
        raise ValueError('Invalid adoption version')
    package = safe(root, '.team-governance/versions/' + version)
    manifest_path = safe(package, 'release.json')
    if digest(manifest_path) != adoption.get('source_package_sha256'):
        raise ValueError('Adoption/release digest mismatch')
    manifest = read(manifest_path)
    if manifest.get('schema') != 'team-method-release/v1' or manifest.get('version') != version:
        raise ValueError('Release schema/version mismatch')
    declared = manifest.get('files')
    if not isinstance(declared, dict) or not declared:
        raise ValueError('Invalid release file manifest')
    actual = set()
    for item in package.rglob('*'):
        rel = item.relative_to(package).as_posix()
        safe(package, rel)
        if item.is_file():
            actual.add(rel)
    if actual != set(declared) | {'release.json'}:
        raise ValueError('Package contains missing or unexpected files')
    for name, expected in declared.items():
        if digest(safe(package, name)) != expected:
            raise ValueError('Package hash mismatch: ' + name)
    if safe(package, 'VERSION').read_text(encoding='utf-8').strip() != version:
        raise ValueError('VERSION mismatch')
    if 'tools/project_check.py' not in declared:
        raise ValueError('Adopted package has no project_check.py')
    checker = safe(package, 'tools/project_check.py')
    if mode == 'check':
        print(json.dumps({'version': version, 'adoption_sha256': digest(adoption_path),
                          'release_sha256': digest(manifest_path), 'profile_sha256': digest(profile_path)}))
    elif mode == 'gate':
        env = dict(os.environ)
        env.pop('PYTHONPATH', None)
        env.pop('PYTHONHOME', None)
        env['PYTHONDONTWRITEBYTECODE'] = '1'
        result = subprocess.run([sys.executable, '-B', str(checker), 'gate', '--repo', str(root),
                                 '--profile', profile, '--format', 'text'], cwd=root, env=env)
        sys.exit(result.returncode)
    else:
        raise ValueError('Unknown fixed bootstrap mode')
except (OSError, ValueError, KeyError, TypeError) as error:
    print('project-hook: ' + str(error), file=sys.stderr)
    sys.exit(2)
'''.strip()


HOOK = ("#!/bin/sh\n# teambuddy project-hook/v1: generated; local Git config selects runtime/profile.\n"
        "set -eu\n"
        "repo=$(git rev-parse --show-toplevel)\n"
        "python=$(git config --local --get teamGovernance.python) || { echo 'project-hook: missing local Python runtime' >&2; exit 2; }\n"
        "profile=$(git config --local --get teamGovernance.profile) || { echo 'project-hook: missing local profile' >&2; exit 2; }\n"
        'exec "$python" -I -B -c ' + shlex.quote(BOOTSTRAP) + ' gate "$repo" "$profile"\n').encode('utf-8')
KEYS = {'python': 'teamGovernance.python', 'profile': 'teamGovernance.profile'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(repo, *args, allow_missing=False):
    result = subprocess.run(['git', '-C', str(repo), *args], capture_output=True)
    if result.returncode and not (allow_missing and result.returncode == 1):
        raise HookError(result.stderr.decode('utf-8', errors='replace').strip() or 'Git failed: ' + ' '.join(args))
    return result.stdout.decode('utf-8', errors='strict').rstrip('\r\n')


def no_links(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return
    if stat.S_ISLNK(info.st_mode) or getattr(info, 'st_file_attributes', 0) & 1024:
        raise HookError('Linked path is not allowed: ' + str(path))


def file_state(path):
    no_links(path)
    if not path.exists():
        return None
    if not path.is_file():
        raise HookError('Expected regular file: ' + str(path))
    # Windows does not expose POSIX executable bits; Git for Windows executes
    # shebang hooks. The actual git-commit tests cover that behavior.
    return {'sha256': sha(path.read_bytes()),
            'executable': os.name == 'nt' or bool(path.stat().st_mode & stat.S_IXUSR)}


def choose_python(value):
    path = Path(value or sys.executable).expanduser()
    if not path.is_absolute() or not path.is_file():
        raise HookError('Python must be an existing absolute executable path: ' + str(path))
    path = path.resolve()
    result = subprocess.run([str(path), '-I', '-B', '-c',
                             'import json,sys; print(json.dumps(list(sys.version_info[:3])))'],
                            capture_output=True, text=True, timeout=15)
    try:
        version = json.loads(result.stdout)
        if result.returncode or version[:2] < [3, 10]:
            raise ValueError()
    except (ValueError, TypeError):
        raise HookError('Selected runtime is not working Python 3.10+: ' + str(path))
    return path.as_posix()


def inspect(repo, profile, python, lock_token=None):
    root = Path(repo).expanduser().absolute()
    no_links(root)
    root = root.resolve()
    if Path(git(root, 'rev-parse', '--show-toplevel')).resolve() != root:
        raise HookError('--repo must name the repository root')
    gitdir = root / '.git'
    no_links(gitdir)
    if not gitdir.is_dir():
        raise HookError('Linked worktrees and external Git directories are not supported')
    for option in ['--absolute-git-dir', '--git-common-dir']:
        value = Path(git(root, 'rev-parse', option))
        actual = (root / value).resolve() if not value.is_absolute() else value.resolve()
        if actual != gitdir.resolve():
            raise HookError('Git directory escapes the standalone checkout: ' + str(actual))
    lock = gitdir / 'team-governance-hook.lock'
    no_links(lock)
    if lock_token is None:
        if lock.exists():
            raise HookError('Hook installation is locked; verify its writer: ' + str(lock))
    elif not lock.is_file() or lock.read_bytes() != lock_token:
        raise HookError('Installation lock ownership changed; preserve and reconcile: ' + str(lock))
    overrides = git(root, 'config', '--show-origin', '--get-all', 'core.hooksPath', allow_missing=True)
    if overrides:
        raise HookError('core.hooksPath is already configured; preserved: ' + overrides)
    worktrees = git(root, 'worktree', 'list', '--porcelain')
    if sum(line.startswith('worktree ') for line in worktrees.splitlines()) != 1:
        raise HookError('Hooks are shared with registered worktrees; remove/reconcile them before installation')
    hooks = gitdir / 'hooks'
    no_links(hooks)
    if hooks.exists() and not hooks.is_dir():
        raise HookError('Hooks path is not a directory: ' + str(hooks))
    hook = hooks / 'pre-commit'
    hook_state = file_state(hook)
    if hook_state and hook.read_bytes() != HOOK:
        raise HookError('Unknown existing pre-commit is preserved: ' + str(hook))
    config = gitdir / 'config'
    config_state = file_state(config)
    state_path = gitdir / 'team-governance-hook-install.json'
    no_links(state_path)
    if state_path.exists():
        raise HookError('Interrupted install requires reconciliation; state preserved at ' + str(state_path))
    p = PurePosixPath(profile)
    if not profile or p.is_absolute() or '..' in p.parts or '\\' in profile or ':' in profile:
        raise HookError('--profile must be a safe repository-relative POSIX path')
    profile = p.as_posix()
    checked = subprocess.run([python, '-I', '-B', '-c', BOOTSTRAP, 'check', str(root), profile],
                             capture_output=True, text=True, timeout=30)
    if checked.returncode:
        raise HookError(checked.stderr.strip() or 'Installed package verification failed')
    package = json.loads(checked.stdout)
    desired = {'python': python, 'profile': profile}
    old = {name: git(root, 'config', '--local', '--get-all', key, allow_missing=True)
           for name, key in KEYS.items()}
    if not hook_state and any(old.values()):
        raise HookError('Unowned/partial teamGovernance local config exists; reconcile before installation')
    snapshot = {'repo': str(root), 'config': config_state, 'hook': hook_state,
                'local_config': old, 'package': package, 'desired': desired,
                'hooks_exists': hooks.exists(), 'worktrees': worktrees,
                'expected_hook_sha256': sha(HOOK)}
    baseline = sha(json.dumps(snapshot, sort_keys=True).encode('utf-8'))
    changes = []
    if hook_state is None:
        changes.append('create .git/hooks/pre-commit')
    elif not hook_state['executable']:
        changes.append('mark owned pre-commit executable')
    changes.extend('set local Git config ' + KEYS[name] for name in KEYS if old[name] != desired[name])
    return {'status': 'preview' if changes else 'already_installed', 'repo': str(root),
            'version': package['version'], 'profile': profile, 'python': python,
            'baseline': baseline, 'changes': changes, 'snapshot': snapshot}


def install(repo, profile, python=None, apply=False, expect_baseline=None):
    runtime = choose_python(python)
    plan = inspect(repo, profile, runtime)
    if expect_baseline and plan['baseline'] != expect_baseline:
        raise HookError('Preview baseline changed; inspect a fresh preview before applying')
    if not apply or not plan['changes']:
        return {k: v for k, v in plan.items() if k != 'snapshot'}
    root = Path(plan['repo'])
    gitdir = root / '.git'
    lock = gitdir / 'team-governance-hook.lock'
    no_links(lock)
    lock_token = os.urandom(24).hex().encode('ascii')
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        raise HookError('Hook installation is locked; verify its writer: ' + str(lock))
    with os.fdopen(fd, 'wb') as stream:
        stream.write(lock_token)
    state_path = gitdir / 'team-governance-hook-install.json'
    state = {'schema': 'team-project-hook-install/v1', 'status': 'applying',
             'before': plan['snapshot'], 'expected_hook_sha256': sha(HOOK)}
    journal_created = False
    try:
        fresh = inspect(root, profile, runtime, lock_token)
        if fresh['baseline'] != plan['baseline']:
            raise HookError('Installation baseline changed before write; nothing was installed')
        with state_path.open('x', encoding='utf-8') as stream:
            json.dump(state, stream, ensure_ascii=False, indent=2)
            stream.write('\n')
        journal_created = True
        for name, key in KEYS.items():
            if plan['snapshot']['local_config'][name] != plan['snapshot']['desired'][name]:
                git(root, 'config', '--local', '--replace-all', key, plan['snapshot']['desired'][name])
        hooks = gitdir / 'hooks'
        no_links(hooks)
        hooks.mkdir(exist_ok=True)
        hook = hooks / 'pre-commit'
        no_links(hook)
        if plan['snapshot']['hook'] is None:
            with hook.open('xb') as stream:
                stream.write(HOOK)
                stream.flush()
                os.fsync(stream.fileno())
        elif hook.read_bytes() != HOOK:
            raise HookError('Owned hook changed during install; preserved')
        if os.name != 'nt':
            hook.chmod(hook.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        if hook.read_bytes() != HOOK or not file_state(hook)['executable']:
            raise HookError('Hook readback did not match')
        for name, key in KEYS.items():
            if git(root, 'config', '--local', '--get-all', key) != plan['snapshot']['desired'][name]:
                raise HookError('Local Git config readback did not match: ' + key)
        state_path.unlink()
        verified = inspect(root, profile, runtime, lock_token)
        if verified['changes']:
            raise HookError('Installed state failed readback')
        return {**{k: v for k, v in verified.items() if k != 'snapshot'}, 'status': 'installed'}
    except BaseException as error:
        if journal_created:
            state.update(status='incomplete', error=str(error))
            state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            raise HookError('Installation incomplete; reconcile state at ' + str(state_path) + ': ' + str(error)) from error
        raise
    finally:
        no_links(lock)
        if lock.is_file() and lock.read_bytes() == lock_token:
            lock.unlink()
        else:
            raise HookError('Installation lock ownership changed; preserved: ' + str(lock))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    command = sub.add_parser('install')
    command.add_argument('--repo', required=True)
    command.add_argument('--profile', required=True)
    command.add_argument('--python', help='Absolute Python executable; default is this process runtime')
    command.add_argument('--apply', action='store_true')
    command.add_argument('--expect-baseline', help='Optional baseline hash returned by a prior preview')
    command.add_argument('--format', choices=['json', 'text'], default='json')
    args = parser.parse_args(argv)
    try:
        result = install(args.repo, args.profile, args.python, args.apply, args.expect_baseline)
        code = 0
    except (HookError, OSError, ValueError, subprocess.SubprocessError) as error:
        result, code = {'status': 'error', 'error': str(error)}, 2
    if args.format == 'json':
        print(json.dumps(result, ensure_ascii=True))
    else:
        print(result['status'] + ': ' + result.get('error', result.get('repo', '')))
        for key in ['version', 'profile', 'python', 'baseline']:
            if key in result:
                print(key + ': ' + result[key])
        for change in result.get('changes', []):
            print('- ' + change)
    return code


if __name__ == '__main__':
    sys.exit(main())
