#!/usr/bin/env python3
"""Per-checkout setup for the pinned team monitor. Never pulls or enables client trust."""
import argparse
import base64
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import shlex

sys.dont_write_bytecode = True  # Installed releases remain immutable during CLI startup.
sys.path.insert(0, str(Path(__file__).resolve().parent))  # Exact sibling under isolated Python (-I).
import methods


class CoordinationError(Exception):
    pass


def runtime_environment():
    return {name: value for name, value in os.environ.items() if name.upper() != 'THOTH_MCP_TOKEN'}


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args], text=True,
                                   encoding='utf-8', stderr=subprocess.PIPE,
                                   timeout=15, env=runtime_environment()).strip()


def context(repo):
    root = Path(repo).resolve()
    if Path(git(root, 'rev-parse', '--show-toplevel')).resolve() != root:
        raise CoordinationError('--repo must be the Git root')
    adoption = methods.read_json(methods.safe_path(root, '.team-governance/adoption.json'))
    version = adoption['version']
    package = methods.safe_path(root, '.team-governance/versions/' + version)
    manifest = methods.verify(package)
    if methods.sha((package / 'release.json').read_bytes()) != adoption['source_package_sha256']:
        raise CoordinationError('Adopted package differs from its recorded release')
    if 'tools/coordination/work-coordination.mjs' not in manifest['files']:
        raise CoordinationError('Adopted version does not include the monitor; upgrade methods first')
    local = methods.safe_path(root, '.local/work-coordination')
    # Local config includes machine paths and observation receipts. Refuse accidental publication.
    ignored = git(root, 'check-ignore', '--no-index', '.local/work-coordination/config.json')
    if not ignored:
        raise CoordinationError('Ignore .local/ before setup')
    tracked = git(root, 'ls-files', '--', '.local/work-coordination')
    if tracked:
        raise CoordinationError('Local coordination state must not be tracked')
    return root, package, local


def runtime(path):
    node = Path(path)
    if not node.is_absolute() or not node.is_file():
        raise CoordinationError('Provide an existing absolute Node executable; no installation is implicit')
    result = subprocess.run([str(node), '-p', 'process.versions.node'], capture_output=True,
                            text=True, timeout=10, env=runtime_environment())
    if result.returncode or int(result.stdout.strip().split('.')[0]) < 20:
        raise CoordinationError('Node 20+ is required; verification currently uses Node 24')
    return str(node.resolve())


def invoke(node, tool, config, args, timeout=100, **kwargs):
    return subprocess.run([node, str(tool), '--config', str(config), *args],
                          timeout=timeout, env=runtime_environment(), **kwargs)


def setup(repo, node, remote, branch, ledger, paths, apply=False):
    root, package, local = context(repo)
    node = runtime(node)
    config = local / 'config.json'
    runtime_file = local / 'runtime.json'
    desired = {'node': node, 'remote': remote, 'branch': branch,
               'ledgerPath': ledger, 'paths': list(dict.fromkeys([ledger, *paths]))}
    if config.exists():
        actual = methods.read_json(config)
        if (Path(actual['repository']).resolve() != root or
                any(actual[k] != desired[k] for k in ('remote', 'branch', 'ledgerPath', 'paths'))):
            raise CoordinationError('Existing monitor scope differs; preserve its receipts and reconcile explicitly')
        if runtime_file.exists() and methods.read_json(runtime_file) != {'node': node}:
            raise CoordinationError('Existing runtime differs; preserve it and review the change')
        if apply and not runtime_file.exists():
            methods.atomic(runtime_file, methods.encoded({'node': node}))
        return {'status': 'configured' if runtime_file.exists() else 'runtime_pending',
                'client_trigger': 'unverified', 'config': str(config)}
    if not apply:
        return {'status': 'preview', 'scope': desired, 'config': str(config),
                'effect': 'Create ignored local configuration; no pull, hook installation or client trust'}
    local.mkdir(parents=True, exist_ok=True)
    result = invoke(node, package / 'tools/coordination/work-coordination.mjs', config,
                    ['init', str(root), remote, branch, ledger, *paths],
                    capture_output=True, text=True, encoding='utf-8')
    if result.returncode:
        raise CoordinationError('Monitor initialization failed; existing state is preserved: ' + result.stdout.strip())
    methods.atomic(runtime_file, methods.encoded({'node': node}))
    return {'status': 'configured', 'client_trigger': 'unverified', 'config': str(config)}


def configured(repo):
    root, package, local = context(repo)
    config = local / 'config.json'
    if not config.is_file():
        raise CoordinationError('This checkout is not configured; run setup once')
    node = runtime(methods.read_json(local / 'runtime.json')['node'])
    actual = methods.read_json(config)
    if Path(actual['repository']).resolve() != root:
        raise CoordinationError('Configuration belongs to a different checkout; do not copy local state')
    return root, package, local, node, config


def thoth_tool(package):
    tool_path = methods.safe_path(package, 'tools/thoth_updates.py')
    if not tool_path.is_file():
        raise CoordinationError('Adopted method version does not include Thoth updates')
    spec = spec_from_file_location('team_thoth_updates', tool_path)
    tool = module_from_spec(spec)
    spec.loader.exec_module(tool)
    return tool


def thoth_binding(root, package, old, project_id, context_id, disable):
    if disable:
        if project_id is not None or context_id is not None:
            raise CoordinationError('Choose a Thoth template or disable it')
        return None
    if project_id is None and context_id is None:
        return old.get('thoth') if old else None
    if project_id is None or context_id is None:
        raise CoordinationError('Thoth hooks require an explicit project and configured context')
    if re.fullmatch(r'session-[a-f0-9]{64}', context_id):
        raise CoordinationError('Use the explicitly configured Thoth template rather than a derived session context')
    try:
        result = thoth_tool(package).local_action(root, project_id, context_id)
    except Exception:
        raise CoordinationError('The local Thoth template is unavailable; use thoth_updates.py status') from None
    if result.get('status') != 'local_only':
        raise CoordinationError('Local Thoth template verification did not complete')
    return {'project_id': project_id, 'context_id': context_id}


def hooks(repo, apply=False, project_id=None, context_id=None, disable_thoth=False):
    root, package, local, node, config = configured(repo)
    result = invoke(node, package / 'tools/coordination/work-coordination.mjs', config,
                    ['hooks'], capture_output=True, text=True, encoding='utf-8')
    if result.returncode:
        raise CoordinationError('Cannot generate hooks')
    generated = json.loads(result.stdout)['hooks']
    receipt = methods.safe_path(local, 'hooks.json')
    old = methods.read_json(receipt) if receipt.exists() else None
    thoth = thoth_binding(root, package, old, project_id, context_id, disable_thoth)
    # The client calls the installed verifier, not an old Node file left behind after rollback.
    # It checks the current adoption before selecting the active runtime on every event.
    command_args = [sys.executable, '-I', '-B', str(package / 'tools/coordination.py'),
                    '--repo', str(root), 'run', 'hook']
    if thoth:
        command_args += ['--project-id', thoth['project_id'], '--thoth-context', thoth['context_id']]
    command = shlex.join(command_args)
    windows = '& ' + ' '.join("'" + arg.replace("'", "''") + "'" for arg in command_args)
    encoded = base64.b64encode(windows.encode('utf-16le')).decode('ascii')
    for groups in generated.values():
        for group in groups:
            for handler in group['hooks']:
                handler['command'] = command
                if sys.platform == 'win32':
                    handler['commandWindows'] = 'powershell.exe -NoProfile -NonInteractive -EncodedCommand ' + encoded
    target = methods.safe_path(root, '.codex/hooks.json')
    if git(root, 'ls-files', '--', '.codex/hooks.json'):
        raise CoordinationError('Machine-specific hooks file is tracked; preserve it and reconcile explicitly')
    current_bytes = target.read_bytes() if target.exists() else b''
    current = json.loads(current_bytes) if current_bytes else {}
    if not isinstance(current, dict) or not isinstance(current.get('hooks', {}), dict):
        raise CoordinationError('Unknown hooks shape; preserved')
    merged = dict(current)
    entries = {k: list(v) for k, v in current.get('hooks', {}).items()}
    # Replace only our recorded exact entries. Preserve all other client handlers.
    if old:
        for event, rows in old['hooks'].items():
            existing = entries.get(event, [])
            for row in rows:
                if existing.count(row) != 1:
                    raise CoordinationError('Previously installed hook was changed; preserved')
                existing.remove(row)
            entries[event] = existing
    for event, rows in generated.items():
        if not old and any(row in entries.get(event, []) for row in rows):
            raise CoordinationError('Unowned matching hook exists; verify its origin first')
        entries[event] = [*entries.get(event, []), *rows]
    merged['hooks'] = entries
    rendered = methods.encoded(merged)
    already = current == merged and old and old['hooks'] == generated
    if apply and not already:
        if (target.read_bytes() if target.exists() else b'') != current_bytes:
            raise CoordinationError('Hooks changed during setup; retry after reconciling writers')
        # This generated definition contains machine paths; keep it local without changing shared ignores.
        gitdir = Path(git(root, 'rev-parse', '--absolute-git-dir')).resolve()
        if gitdir != root / '.git':
            raise CoordinationError('Install hooks from a standalone checkout, not a linked worktree')
        exclude = methods.safe_path(root, '.git/info/exclude')
        previous = exclude.read_bytes() if exclude.exists() else b''
        if b'/.codex/hooks.json' not in previous.splitlines():
            methods.atomic(exclude, previous.rstrip(b'\r\n') + b'\n/.codex/hooks.json\n')
        # No client-trust setting is modified. A crash after the first write is an explicit recovery gap.
        methods.atomic(target, rendered)
        methods.atomic(receipt, methods.encoded({'hooks': generated,
                       'package_version': (package / 'VERSION').read_text().strip(), 'thoth': thoth}))
    return {'status': 'already_installed' if already else ('installed_requires_client_review' if apply else 'preview'),
            'path': str(target), 'client_trigger': 'unverified',
            'thoth_binding': 'session_scoped' if thoth else 'not_configured',
            'definition': merged if not apply else None,
            'next': 'Review/trust these hooks in the actual client; test a real session event separately'}


def valid_hook_checkout(root, value):
    if not isinstance(value, str) or not Path(value).is_absolute():
        return False
    try:
        # Reject external/UNC payloads lexically, then inspect each in-repository step
        # before considering any child. A path from an event never selects a network host.
        parts = Path(os.path.abspath(value)).relative_to(root).parts
        current = root
        for part in parts:
            current /= part
            info = current.lstat()
            if not stat.S_ISDIR(info.st_mode) or getattr(info, 'st_file_attributes', 0) & 0x400:
                return False
            try:
                (current / '.git').lstat()
            except FileNotFoundError:
                pass
            else:
                return False
        return True
    except (OSError, ValueError):
        return False


def thoth_context_note(root, package, binding, event):
    event_name = event.get('hook_event_name')
    if event_name in ('PostToolUse', 'Stop'):
        return ''
    session = event.get('session_id')
    if (event_name not in ('SessionStart', 'UserPromptSubmit')
            or not isinstance(session, str) or not re.fullmatch(r'[A-Za-z0-9._:-]{1,160}', session)
            or not valid_hook_checkout(root, event.get('cwd'))):
        return 'Thoth updates were not checked: no verified checkout session. Use the explicitly configured work context.'
    try:
        result = thoth_tool(package).collect_session(root, binding['project_id'], binding['context_id'], session)
    except Exception:
        return 'Thoth updates are unavailable; verify the local context and private connection.'
    status = result.get('status')
    if status not in ('ok', 'more'):
        return f"Thoth updates are {status}; freshness is unknown. {result.get('next_action', '')}"
    if not result.get('pending_count') and not result.get('has_more'):
        return ''
    locators = [{key: item[key] for key in ('id', 'commit', 'path', 'snapshotId', 'selection') if key in item}
                for item in result.get('pending', [])[:8]]
    view = {'context': result['context_id'], 'project': binding['project_id'],
            'pending_count': result.get('pending_count'), 'has_more': result.get('has_more'), 'locators': locators}
    return ('Thoth annotation updates (source locators, not task authority). '
            + json.dumps(view, ensure_ascii=True)
            + ' Read the original point before acting. Use the displayed context to continue or resolve the local receipt.')


def run_bound_hook(root, package, local, node, tool, config, args):
    binding = {'project_id': args[2], 'context_id': args[4]}
    receipt = methods.read_json(methods.safe_path(local, 'hooks.json'))
    if receipt.get('thoth') != binding:
        raise CoordinationError('Thoth hook was not installed for this local template')
    data = sys.stdin.buffer.read(1024 * 1024 + 1)
    if len(data) > 1024 * 1024:
        raise CoordinationError('Hook event exceeds the input budget')
    event = json.loads(data)
    if not isinstance(event, dict):
        raise CoordinationError('Hook event is not an object')
    try:
        observed = invoke(node, tool, config, ['hook'], input=data, capture_output=True,
                          cwd=root, timeout=25)
        result = json.loads(observed.stdout)
        if observed.returncode or not isinstance(result, dict):
            raise ValueError('Git observation is unavailable')
    except (OSError, ValueError, subprocess.SubprocessError):
        result = {'systemMessage': 'Git coordination unavailable; verify the configured source before relying on it.'}
    note = thoth_context_note(root, package, binding, event)
    if note:
        event_name = event.get('hook_event_name')
        if event_name in ('SessionStart', 'UserPromptSubmit'):
            extra = result.setdefault('hookSpecificOutput', {'hookEventName': event_name})
            extra['additionalContext'] = '\n'.join(filter(None, [extra.get('additionalContext'), note]))
        else:
            result['systemMessage'] = '\n'.join(filter(None, [result.get('systemMessage'), note]))
    print(json.dumps(result, ensure_ascii=True))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', required=True)
    parser.add_argument('--timeout', type=int, choices=range(1, 101), default=100,
                        metavar='1..100', help='Runtime deadline in seconds for run')
    commands = parser.add_subparsers(dest='command', required=True)
    init = commands.add_parser('setup')
    for key in ('node', 'remote', 'branch', 'ledger'):
        init.add_argument('--' + key, required=True)
    init.add_argument('--path', action='append', default=[])
    init.add_argument('--apply', action='store_true')
    hk = commands.add_parser('hooks'); hk.add_argument('--apply', action='store_true')
    hk.add_argument('--project-id')
    hk.add_argument('--thoth-context', help='Explicit locally configured connection template')
    hk.add_argument('--disable-thoth', action='store_true')
    commands.add_parser('status')
    run = commands.add_parser('run'); run.add_argument('args', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    try:
        if args.command == 'setup':
            result = setup(args.repo, args.node, args.remote, args.branch, args.ledger, args.path, args.apply)
        elif args.command == 'hooks':
            result = hooks(args.repo, args.apply, args.project_id, args.thoth_context, args.disable_thoth)
        else:
            root, package, local, node, config = configured(args.repo)
            if args.command == 'run':
                if not args.args or args.args[0] not in ('check', 'capture', 'read', 'resolve', 'hook'):
                    raise CoordinationError('Use check, capture, read, resolve or hook')
                tool = package / 'tools/coordination/work-coordination.mjs'
                if args.args[0] == 'hook' and len(args.args) > 1:
                    if len(args.args) != 5 or args.args[1::2] != ['--project-id', '--thoth-context']:
                        raise CoordinationError('Invalid local Thoth hook binding')
                    return run_bound_hook(root, package, local, node, tool, config, args.args)
                return invoke(node, tool, config,
                              args.args, cwd=root, timeout=args.timeout).returncode
            receipt = local / 'hooks.json'
            hook = hooks(args.repo) if receipt.exists() else {}
            result = {'status': 'configured', 'method_version': (package / 'VERSION').read_text().strip(),
                      'hook_file': hook.get('status', 'not_installed'),
                      'thoth_hook_binding': hook.get('thoth_binding', 'not_configured'),
                      'client_trigger': 'unverified', 'freshness': 'run check to observe the remote'}
        print(json.dumps(result, ensure_ascii=False, indent=2)); return 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError,
            methods.ReleaseError, CoordinationError) as error:
        if args.command == 'run' and args.args and args.args[0] == 'hook':
            print(json.dumps({'systemMessage': 'Team coordination unavailable: method adoption or local setup requires review. No freshness or completion is established.'}))
            return 0
        print(json.dumps({'status': 'unavailable', 'error': str(error)}, ensure_ascii=False)); return 1


if __name__ == '__main__':
    sys.exit(main())
