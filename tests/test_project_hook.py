"""Git-trigger mechanics with a synthetic, digest-verified release and gate stub.

Real project_check save/gate behavior is covered by its own integration suite.
"""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('project_hook', Path(__file__).parents[1] / 'tools/project_hook.py')
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)

STUB = r'''
import argparse, hashlib, json, pathlib, subprocess, sys
p = argparse.ArgumentParser()
p.add_argument('command')
p.add_argument('--repo', required=True)
p.add_argument('--profile', required=True)
p.add_argument('--format')
a = p.parse_args()
root = pathlib.Path(a.repo)
def git(*args):
    return subprocess.check_output(['git', '-C', str(root), *args]).decode().strip()
state = {'profile': hashlib.sha256((root / a.profile).read_bytes()).hexdigest(),
         'index': git('write-tree'), 'version': pathlib.Path(__file__).parents[1].joinpath('VERSION').read_text()}
receipt = root / '.local/receipt.json'
if a.command == 'save':
    receipt.parent.mkdir(exist_ok=True)
    receipt.write_text(json.dumps(state))
elif a.command != 'gate' or not receipt.exists() or json.loads(receipt.read_text()) != state:
    print('synthetic gate: missing or stale successful save', file=sys.stderr)
    sys.exit(1)
'''.lstrip()


class HookTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.repo = self.base / '用户 project with spaces'
        self.repo.mkdir()
        # Never depend on a user's global hooks, signing, or template configuration.
        self.env = patch.dict(os.environ, {'GIT_CONFIG_NOSYSTEM': '1', 'GIT_CONFIG_GLOBAL': str(self.base / 'empty-gitconfig'),
                                          'GIT_TEMPLATE_DIR': str(self.base / 'empty-template')})
        (self.base / 'empty-template').mkdir()
        self.env.start()
        self.addCleanup(self.env.stop)
        self.git('init')
        self.git('config', 'user.name', 'Synthetic Tester')
        self.git('config', 'user.email', 'synthetic@example.invalid')
        self.git('config', 'commit.gpgsign', 'false')
        (self.repo / '.gitignore').write_text('.local/\n', encoding='utf-8')
        (self.repo / 'profile.json').write_text('{"synthetic": true}\n', encoding='utf-8')
        (self.repo / 'work.txt').write_text('first\n', encoding='utf-8')
        self.make_package()
        self.git('add', '.gitignore', 'profile.json', 'work.txt', '.team-governance')
        self.git('commit', '-m', 'initial synthetic project')
        (self.repo / 'work.txt').write_text('second\n', encoding='utf-8')
        self.git('add', 'work.txt')

    def git(self, *args, check=True):
        result = subprocess.run(['git', '-C', str(self.repo), *args], capture_output=True, text=True,
                                encoding='utf-8', errors='backslashreplace')
        if check and result.returncode:
            self.fail(result.stdout + result.stderr)
        return result

    def make_package(self, version='0.2.0'):
        self.package = self.repo / '.team-governance/versions' / version
        files = {'VERSION': version + '\n', 'tools/project_check.py': STUB}
        for i in range(10):
            files[f'skills/skill-{i}/SKILL.md'] = f'---\nname: skill-{i}\ndescription: synthetic\n---\n'
        for rel, content in files.items():
            path = self.package / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content.encode('utf-8'))
        manifest = {'schema': 'team-method-release/v1', 'version': version,
                    'skills': [f'skill-{i}' for i in range(10)],
                    'files': {rel: h.sha((self.package / rel).read_bytes()) for rel in files}}
        release = self.package / 'release.json'
        release.write_text(json.dumps(manifest), encoding='utf-8')
        adoption = {'schema': 'team-method-adoption/v1', 'version': version,
                    'source_package_sha256': h.sha(release.read_bytes())}
        (self.repo / '.team-governance/adoption.json').write_text(json.dumps(adoption), encoding='utf-8')

    def install(self, **kw):
        return h.install(self.repo, 'profile.json', sys.executable, **kw)

    def save(self):
        subprocess.run([sys.executable, '-B', str(self.package / 'tools/project_check.py'), 'save',
                        '--repo', str(self.repo), '--profile', 'profile.json'], check=True, capture_output=True)

    def snapshot(self):
        return {p.relative_to(self.repo).as_posix(): (p.read_bytes(), p.stat().st_mode)
                for p in self.repo.rglob('*') if p.is_file()}

    def test_preview_is_read_only_and_apply_is_idempotent(self):
        before = self.snapshot()
        plan = self.install()
        self.assertEqual('preview', plan['status'])
        self.assertEqual(before, self.snapshot())
        self.assertEqual('installed', self.install(apply=True, expect_baseline=plan['baseline'])['status'])
        installed = self.snapshot()
        self.assertEqual('already_installed', self.install(apply=True)['status'])
        self.assertEqual(installed, self.snapshot())
        self.assertEqual(h.HOOK, (self.repo / '.git/hooks/pre-commit').read_bytes())

    def test_plain_commit_requires_save_and_current_index(self):
        self.install(apply=True)
        rejected = self.git('commit', '-m', 'must fail', check=False)
        self.assertNotEqual(0, rejected.returncode)
        self.assertIn('missing or stale successful save', rejected.stderr)
        self.save()
        (self.repo / 'work.txt').write_text('third\n', encoding='utf-8')
        self.git('add', 'work.txt')
        self.assertNotEqual(0, self.git('commit', '-m', 'stale index', check=False).returncode)
        self.save()
        self.git('commit', '-m', 'saved same-version index')
        self.assertEqual('saved same-version index', self.git('log', '-1', '--format=%s').stdout.strip())

    def test_changed_profile_rejects_commit_even_without_staging_it(self):
        self.install(apply=True)
        self.save()
        (self.repo / 'profile.json').write_text('{"synthetic": "changed"}\n', encoding='utf-8')
        self.assertNotEqual(0, self.git('commit', '-m', 'changed profile', check=False).returncode)

    def test_unknown_pre_commit_and_other_hooks_are_preserved(self):
        hooks = self.repo / '.git/hooks'
        hooks.mkdir(exist_ok=True)
        (hooks / 'pre-commit').write_text('#!/bin/sh\nexit 0\n', encoding='utf-8')
        (hooks / 'post-commit').write_text('user hook', encoding='utf-8')
        before = self.snapshot()
        with self.assertRaisesRegex(h.HookError, 'Unknown existing pre-commit'):
            self.install(apply=True)
        self.assertEqual(before, self.snapshot())
        (hooks / 'pre-commit').unlink()
        self.install(apply=True)
        self.assertEqual('user hook', (hooks / 'post-commit').read_text(encoding='utf-8'))

    def test_local_and_global_core_hookspath_are_preserved(self):
        for scope in ['--local', '--global']:
            with self.subTest(scope=scope):
                self.git('config', scope, 'core.hooksPath', 'custom-hooks')
                before = self.snapshot()
                with self.assertRaisesRegex(h.HookError, 'core.hooksPath'):
                    self.install(apply=True)
                self.assertEqual(before, self.snapshot())
                self.assertEqual('custom-hooks', self.git('config', scope, '--get', 'core.hooksPath').stdout.strip())
                self.git('config', scope, '--unset', 'core.hooksPath')

    def test_tampered_package_and_adoption_version_fail_closed(self):
        self.install(apply=True)
        self.save()
        checker = self.package / 'tools/project_check.py'
        checker.write_text('raise RuntimeError("must not execute")\n', encoding='utf-8')
        result = self.git('commit', '-m', 'tampered checker', check=False)
        self.assertNotEqual(0, result.returncode)
        self.assertIn('Package hash mismatch', result.stderr)
        self.assertNotIn('RuntimeError', result.stderr)
        adoption = self.repo / '.team-governance/adoption.json'
        data = json.loads(adoption.read_text())
        data['version'] = '../outside'
        adoption.write_text(json.dumps(data))
        result = self.git('commit', '-m', 'unsafe adoption', check=False)
        self.assertNotEqual(0, result.returncode)
        self.assertIn('Invalid adoption version', result.stderr)

    def test_adoption_change_selects_new_verified_version(self):
        self.install(apply=True)
        self.save()
        self.make_package('0.3.0')
        self.assertNotEqual(0, self.git('commit', '-m', 'old version receipt', check=False).returncode)
        self.git('add', '.team-governance')
        self.save()
        self.git('commit', '-m', 'new adopted version')

    def test_invalid_profile_paths_and_python_are_rejected(self):
        for path in ['../profile.json', '/profile.json', 'C:/profile.json', '..\\profile.json']:
            with self.subTest(path=path), self.assertRaises(h.HookError):
                h.install(self.repo, path, sys.executable, apply=True)
        with self.assertRaisesRegex(h.HookError, 'absolute executable'):
            h.install(self.repo, 'profile.json', 'python', apply=True)
        self.assertFalse((self.repo / '.git/hooks/pre-commit').exists())

    def test_python_version_boundary_matches_checker(self):
        for version, supported in [([3, 9, 20], False), ([3, 10, 0], True)]:
            result = subprocess.CompletedProcess([], 0, json.dumps(version), '')
            with self.subTest(version=version), patch.object(h.subprocess, 'run', return_value=result):
                if supported:
                    self.assertEqual(Path(sys.executable).resolve().as_posix(), h.choose_python(sys.executable))
                else:
                    with self.assertRaisesRegex(h.HookError, 'Python 3.10'):
                        h.choose_python(sys.executable)

    def test_symlink_hook_and_hooks_directory_are_rejected(self):
        outside = self.base / 'outside-hook'
        outside.write_text('user file')
        hooks = self.repo / '.git/hooks'
        hooks.mkdir(exist_ok=True)
        hook = hooks / 'pre-commit'
        try:
            hook.symlink_to(outside)
        except OSError as error:
            self.skipTest('Symlink creation unavailable: ' + str(error))
        with self.assertRaisesRegex(h.HookError, 'Linked path'):
            self.install(apply=True)
        self.assertEqual('user file', outside.read_text())
        hook.unlink()
        hooks.rmdir()
        outside_dir = self.base / 'outside-hooks'
        outside_dir.mkdir()
        hooks.symlink_to(outside_dir, target_is_directory=True)
        with self.assertRaisesRegex(h.HookError, 'Linked path'):
            self.install(apply=True)
        self.assertEqual([], list(outside_dir.iterdir()))

    def test_linked_and_shared_worktree_hooks_are_not_installed(self):
        linked = self.base / 'linked'
        self.git('worktree', 'add', '--detach', str(linked))
        with self.assertRaisesRegex(h.HookError, 'shared with registered worktrees'):
            self.install(apply=True)
        with self.assertRaisesRegex(h.HookError, 'Linked worktrees'):
            h.install(linked, 'profile.json', sys.executable, apply=True)
        self.assertFalse((self.repo / '.git/hooks/pre-commit').exists())

    @unittest.skipUnless(os.name == 'nt', 'Windows junction test')
    def test_windows_junction_hooks_directory_is_preserved(self):
        hooks = self.repo / '.git/hooks'
        if hooks.exists():
            hooks.rmdir()
        outside = self.base / 'junction-target'
        outside.mkdir()
        (outside / 'user-file').write_text('preserve')
        # mklink /J is a local NTFS test fixture, not a configurable hook command.
        result = subprocess.run(['cmd', '/c', 'mklink', '/J', str(hooks), str(outside)], capture_output=True)
        if result.returncode:
            self.skipTest('Junction creation unavailable')
        try:
            with self.assertRaisesRegex(h.HookError, 'Linked path'):
                self.install(apply=True)
            self.assertEqual('preserve', (outside / 'user-file').read_text())
            self.assertFalse((outside / 'pre-commit').exists())
        finally:
            # Remove only the test-owned junction entry, never recurse its target.
            os.rmdir(hooks)

    @unittest.skipUnless(os.name == 'nt', 'Windows junction test')
    def test_windows_package_junction_blocks_runtime_gate(self):
        self.install(apply=True)
        self.save()
        outside = self.base / 'relocated-package'
        self.package.rename(outside)
        result = subprocess.run(['cmd', '/c', 'mklink', '/J', str(self.package), str(outside)], capture_output=True)
        if result.returncode:
            self.skipTest('Junction creation unavailable')
        try:
            result = self.git('commit', '-m', 'linked package', check=False)
            self.assertNotEqual(0, result.returncode)
            self.assertIn('Linked path is not allowed', result.stderr)
        finally:
            os.rmdir(self.package)

    def test_missing_checker_and_unowned_partial_config_are_rejected(self):
        self.git('config', '--local', 'teamGovernance.python', sys.executable)
        with self.assertRaisesRegex(h.HookError, 'Unowned/partial'):
            self.install(apply=True)
        self.git('config', '--local', '--unset', 'teamGovernance.python')
        checker = self.package / 'tools/project_check.py'
        checker.unlink()
        release = self.package / 'release.json'
        manifest = json.loads(release.read_text())
        del manifest['files']['tools/project_check.py']
        release.write_text(json.dumps(manifest))
        adoption = self.repo / '.team-governance/adoption.json'
        state = json.loads(adoption.read_text())
        state['source_package_sha256'] = h.sha(release.read_bytes())
        adoption.write_text(json.dumps(state))
        with self.assertRaisesRegex(h.HookError, 'no project_check.py'):
            self.install(apply=True)
        self.assertFalse((self.repo / '.git/hooks/pre-commit').exists())

    def test_stale_preview_and_change_before_write_are_rejected(self):
        preview = self.install()
        self.git('config', 'test.unrelated', 'changed')
        with self.assertRaisesRegex(h.HookError, 'Preview baseline changed'):
            self.install(apply=True, expect_baseline=preview['baseline'])
        original = h.inspect
        calls = 0
        def changed(*args):
            nonlocal calls
            calls += 1
            if calls == 2:
                self.git('config', 'test.unrelated', 'changed again')
            return original(*args)
        with patch.object(h, 'inspect', changed), self.assertRaisesRegex(h.HookError, 'baseline changed before write'):
            self.install(apply=True)
        self.assertFalse((self.repo / '.git/hooks/pre-commit').exists())
        self.assertFalse((self.repo / '.git/team-governance-hook-install.json').exists())

    def test_partial_write_leaves_explicit_journal_and_blocks_retry(self):
        original = h.git
        def fail_profile(repo, *args, **kwargs):
            if args[:3] == ('config', '--local', '--replace-all') and args[3] == h.KEYS['profile']:
                raise h.HookError('synthetic config write failure')
            return original(repo, *args, **kwargs)
        with patch.object(h, 'git', fail_profile), self.assertRaisesRegex(h.HookError, 'Installation incomplete'):
            self.install(apply=True)
        state = self.repo / '.git/team-governance-hook-install.json'
        self.assertEqual('incomplete', json.loads(state.read_text())['status'])
        self.assertFalse((self.repo / '.git/hooks/pre-commit').exists())
        self.assertFalse((self.repo / '.git/team-governance-hook.lock').exists())
        with self.assertRaisesRegex(h.HookError, 'Interrupted install requires reconciliation'):
            self.install(apply=True)

    def test_other_writer_lock_blocks_preview_reinstall_and_commit(self):
        self.install(apply=True)
        self.save()
        lock = self.repo / '.git/team-governance-hook.lock'
        lock.write_text('another writer', encoding='utf-8')
        for apply in [False, True]:
            with self.subTest(apply=apply), self.assertRaisesRegex(h.HookError, 'installation is locked'):
                self.install(apply=apply)
            self.assertEqual('another writer', lock.read_text())
        result = self.git('commit', '-m', 'active installer', check=False)
        self.assertNotEqual(0, result.returncode)
        self.assertIn('installation is active or incomplete', result.stderr)


if __name__ == '__main__':
    unittest.main()
