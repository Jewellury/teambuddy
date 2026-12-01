import json
import os
import shlex
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import coordination as c
import coordination_export as export
import methods


class ChildCoordinationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='team-child-')
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.node = os.environ.get('COORDINATION_NODE')
        if not self.node:
            self.fail('Set COORDINATION_NODE to the actual Node executable for this integration suite')
        self.package = self.base / 'package'
        methods.build(ROOT, self.package)
        self.peer = self.base / 'peer'; self.peer.mkdir()
        self.remote = self.base / 'shared.git'
        self.git(self.base, 'init', '-q', '--bare', '-b', 'main', str(self.remote))
        self.git(self.peer, 'init', '-q', '-b', 'main')
        self.git(self.peer, 'config', 'user.name', 'Fixture')
        self.git(self.peer, 'config', 'user.email', 'fixture@example.invalid')
        (self.peer / '.gitignore').write_text('.local/\n', encoding='utf-8')
        (self.peer / 'current.md').write_text('Original next action\n', encoding='utf-8')
        self.git(self.peer, 'add', '.gitignore', 'current.md')
        self.git(self.peer, 'commit', '-qm', 'Initial')
        self.git(self.peer, 'remote', 'add', 'origin', str(self.remote))
        self.git(self.peer, 'push', '-qu', 'origin', 'main')
        self.child = self.base / 'child'
        self.git(self.base, 'clone', '-q', str(self.remote), str(self.child))
        methods.install(self.package, self.child)

    def git(self, root, *args):
        return subprocess.check_output(['git', '-C', str(root), *args], encoding='utf-8',
                                       stderr=subprocess.PIPE, timeout=15).strip()

    def setup(self, apply=True):
        return c.setup(self.child, self.node, 'origin', 'main', 'current.md', [], apply)

    def cli(self, *args):
        tool = self.child / '.team-governance/versions' / (ROOT / 'VERSION').read_text().strip() / 'tools/coordination.py'
        result = subprocess.run([sys.executable, str(tool), '--repo', str(self.child), *args],
                                capture_output=True, encoding='utf-8', timeout=100)
        return result, json.loads(result.stdout)

    def test_independent_child_observes_published_change_without_moving_dirty_branch(self):
        preview = self.setup(False)
        self.assertEqual('preview', preview['status'])
        self.assertFalse((self.child / '.local/work-coordination/config.json').exists())
        self.setup()
        self.git(self.child, 'switch', '-qc', 'codex/my-work')
        (self.child / 'current.md').write_text('Uncommitted personal work\n')
        head = self.git(self.child, 'rev-parse', 'HEAD')
        (self.peer / 'current.md').write_text('New shared responsibility\n')
        self.git(self.peer, 'commit', '-qam', 'Arrange next work')
        self.git(self.peer, 'push', '-q', 'origin', 'main')
        result, observation = self.cli('run', 'check')
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertEqual('available', observation['availability'])
        self.assertIn('shared_change', json.dumps(observation))
        self.assertEqual(head, self.git(self.child, 'rev-parse', 'HEAD'))
        self.assertEqual('codex/my-work', self.git(self.child, 'branch', '--show-current'))
        self.assertEqual('Uncommitted personal work\n', (self.child / 'current.md').read_text())
        self.assertFalse((self.child / 'source/thoth').exists())

    def test_project_entry_checks_configured_git_remote_without_claiming_client_trigger(self):
        self.setup()
        self.git(self.child, 'switch', '-qc', 'codex/personal')
        (self.child / 'README.md').write_text('Fixture readme.\n', encoding='utf-8')
        (self.child / 'AGENTS.md').write_text('Fixture rules.\n', encoding='utf-8')
        version = (ROOT / 'VERSION').read_text().strip()
        profile = {'schema': 'team-project-check-profile/v1', 'project_id': 'child',
                   'entries': {'rules': 'AGENTS.md', 'readme': 'README.md', 'current': 'current.md'},
                   'methods': {'adoption': '.team-governance/adoption.json', 'expected_version': version}}
        (self.child / 'project-check.json').write_text(json.dumps(profile), encoding='utf-8')
        head = self.git(self.child, 'rev-parse', 'HEAD')
        (self.peer / 'current.md').write_text('Published update.\n', encoding='utf-8')
        self.git(self.peer, 'commit', '-qam', 'Change source')
        self.git(self.peer, 'push', 'origin', 'main')
        tool = self.child / '.team-governance/versions' / version / 'tools/project_check.py'

        def enter(*flags):
            args = [sys.executable, '-I', '-B', str(tool), 'enter', '--repo', str(self.child),
                    '--profile', 'project-check.json', *flags]
            run = subprocess.run(args, capture_output=True, encoding='utf-8', timeout=100)
            self.assertEqual(0, run.returncode, run.stdout + run.stderr)
            return json.loads(run.stdout)['collaboration']['git_monitor']

        self.assertEqual('unknown', enter()['freshness'])
        observed = enter('--observe-remote')
        self.assertEqual('observed', observed['freshness'])
        self.assertEqual('unverified', observed['client_trigger'])
        self.assertIn('shared_change', json.dumps(observed))
        self.remote.rename(self.base / 'remote-offline.git')
        unavailable = enter('--observe-remote')
        self.assertEqual('unavailable', unavailable['freshness'])
        self.assertNotIn('observation', unavailable)
        self.assertEqual(head, self.git(self.child, 'rev-parse', 'HEAD'))

    def test_hooks_preserve_other_handlers_and_remain_local_and_unverified(self):
        self.setup()
        target = self.child / '.codex/hooks.json'; target.parent.mkdir()
        other = {'hooks': [{'type': 'command', 'command': 'echo keep-me'}]}
        target.write_text(json.dumps({'hooks': {'Stop': [other]}, 'custom': True}))
        before = target.read_bytes()
        self.assertEqual('preview', c.hooks(self.child)['status'])
        self.assertEqual(before, target.read_bytes())
        self.assertEqual('installed_requires_client_review', c.hooks(self.child, True)['status'])
        output = json.loads(target.read_bytes())
        self.assertTrue(output['custom'])
        self.assertIn(other, output['hooks']['Stop'])
        self.assertEqual('already_installed', c.hooks(self.child, True)['status'])
        self.assertEqual('.codex/hooks.json', self.git(self.child, 'check-ignore', '.codex/hooks.json'))
        _, status = self.cli('status')
        self.assertEqual('unverified', status['client_trigger'])
        output['hooks']['Stop'].pop()
        target.write_text(json.dumps(output))
        with self.assertRaises(c.CoordinationError): c.hooks(self.child, True)

    def test_generated_session_hook_reads_independent_thoth_receipts_after_git(self):
        from test_thoth_updates import CONTEXT, PROJECT, TOKEN, WORKSPACE, credential, inbox, note, response, serve

        self.setup()
        allowed = True

        def reply(params):
            if not allowed:
                return 401, {}, {'error': 'fixture unauthorized'}
            cursor = params['arguments'].get('cursor')
            return 200, {}, response(cursor=cursor) if cursor else response(note('seen-1'), cursor='seen-1')

        with credential(TOKEN), serve(reply) as (origin, requests):
            inbox.configure(self.child, PROJECT, CONTEXT, origin, WORKSPACE, fixture=True)
            preview = c.hooks(self.child, project_id=PROJECT, context_id=CONTEXT)
            self.assertEqual(preview['thoth_binding'], 'session_scoped')
            self.assertEqual(requests, [])
            c.hooks(self.child, True, PROJECT, CONTEXT)
            definition = json.loads((self.child / '.codex/hooks.json').read_bytes())
            handler = definition['hooks']['SessionStart'][0]['hooks'][0]
            command = handler['commandWindows'].split(' ') if sys.platform == 'win32' else shlex.split(handler['command'])
            self.assertNotIn(TOKEN, json.dumps(definition))

            def event(session=None, cwd=None, event_name='SessionStart'):
                body = {'hook_event_name': event_name, 'cwd': str(cwd or self.child)}
                if session:
                    body['session_id'] = session
                run = subprocess.run(command, input=json.dumps(body), capture_output=True, encoding='utf-8', timeout=60)
                self.assertEqual(run.returncode, 0, run.stderr)
                return json.loads(run.stdout)

            invalid = event()
            self.assertIn('no verified checkout session', json.dumps(invalid))
            wrong_root = event('session-1', self.peer)
            self.assertIn('no verified checkout session', json.dumps(wrong_root))
            nested = self.child / 'nested'
            nested.mkdir()
            self.git(nested, 'init', '-q')
            self.assertIn('no verified checkout session', json.dumps(event('session-1', nested)))
            self.assertEqual(requests, [])
            one = event('session-1')['hookSpecificOutput']['additionalContext']
            repeated = event('session-1', event_name='UserPromptSubmit')['hookSpecificOutput']['additionalContext']
            two = event('session-2')['hookSpecificOutput']['additionalContext']
            self.assertEqual(one, repeated)
            self.assertIn('seen-1', one)
            self.assertNotEqual(one, two)
            page_calls = [record[2] for record in requests if record[2]['method'] == 'tools/call']
            self.assertEqual([x['params']['arguments'].get('cursor') for x in page_calls], [None, 'seen-1', None])
            allowed = False
            revoked = json.dumps(event('session-1'))
            self.assertIn('freshness is unknown', revoked)
            self.assertNotIn('seen-1', revoked)
            disabled = c.hooks(self.child, True, disable_thoth=True)
            self.assertEqual(disabled['thoth_binding'], 'not_configured')

    def test_tampering_or_copied_local_config_is_not_a_ready_checkout(self):
        self.setup()
        config = self.child / '.local/work-coordination/config.json'
        value = json.loads(config.read_bytes()); value['repository'] = str(self.peer)
        config.write_text(json.dumps(value))
        result, status = self.cli('status')
        self.assertEqual(1, result.returncode)
        self.assertEqual('unavailable', status['status'])
        runtime = self.child / '.team-governance/versions' / (ROOT / 'VERSION').read_text().strip() / 'tools/coordination/work-coordination.mjs'
        runtime.write_text('tampered')
        with self.assertRaises(methods.ReleaseError): c.context(self.child)

    def test_installed_client_hook_stops_when_adoption_rolls_back(self):
        self.setup()
        c.hooks(self.child, True)
        handler = json.loads((self.child / '.codex/hooks.json').read_bytes())['hooks']['SessionStart'][0]['hooks'][0]
        if sys.platform == 'win32':
            command = handler['commandWindows'].split(' ')
        else:
            command = shlex.split(handler['command'])
        def event():
            result = subprocess.run(command, input=json.dumps({'hook_event_name': 'SessionStart', 'session_id': 'test-session'}),
                                    capture_output=True, encoding='utf-8', timeout=100)
            self.assertEqual(0, result.returncode, result.stdout + result.stderr)
            return json.loads(result.stdout)
        before = event()
        self.assertNotIn('systemMessage', before)
        methods.install(ROOT / '.team-governance/versions/0.3.0', self.child, 'rollback')
        after = event()
        self.assertIn('unavailable', after['systemMessage'])
        self.assertNotIn('hookSpecificOutput', after)

    def test_missing_runtime_and_unignored_state_do_not_claim_installation(self):
        with self.assertRaises(c.CoordinationError):
            c.setup(self.child, str(self.base / 'missing-node'), 'origin', 'main', 'current.md', [], True)
        self.assertFalse((self.child / '.local/work-coordination/config.json').exists())
        (self.child / '.gitignore').write_text('')
        with self.assertRaises(subprocess.CalledProcessError): self.setup()

    def test_runtime_export_is_exact_immutable_and_usable_without_parent_checkout(self):
        destination = self.base / 'native-runtime'
        receipt = export.export(self.package, destination)
        for name, digest in receipt['files'].items():
            self.assertEqual(digest, methods.sha((destination / name).read_bytes()))
        self.assertEqual({'work-coordination.mjs', 'read-work-receipt.mjs', 'LICENSE'}, set(receipt['files']))
        with self.assertRaises(methods.ReleaseError): export.export(self.package, destination)
        result = subprocess.run([self.node, str(destination / 'work-coordination.mjs'),
                                 '--config', str(self.base / 'missing.json'), 'check'],
                                capture_output=True, encoding='utf-8', timeout=15)
        self.assertEqual(1, result.returncode)
        self.assertIn('unavailable', result.stdout)


if __name__ == '__main__':
    unittest.main()
