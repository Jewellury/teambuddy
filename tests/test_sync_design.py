import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('sync_design', Path(__file__).parents[1] / 'tools/sync_design.py')
s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)


class DesignSyncTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name); self.source = self.base / '研究'; self.target = self.base / '父项目'
        self.source.mkdir()
        self.git('init', '-b', 'main'); self.git('config', 'user.name', 'Synthetic Test'); self.git('config', 'user.email', 'test@example.invalid')
        self.git('config', 'core.autocrlf', 'false'); self.git('remote', 'add', 'origin', 'https://gitee.com/example/research.git')
        html = self.source / s.SOURCE; html.parent.mkdir()
        html.write_text('<html><body><h1 id="goal">共同目标</h1><a href="#goal">目标</a><a href="../docs/reference.md#part">参考</a></body></html>', encoding='utf-8')
        (self.source / 'docs').mkdir()
        (self.source / 'docs/reference.md').write_text('# 来源\n<a id="part"></a>\n[深入](deep.md)\n', encoding='utf-8')
        (self.source / 'docs/deep.md').write_text('more', encoding='utf-8')
        self.commit()

    def git(self, *args):
        return subprocess.check_output(['git', '-c', 'safe.directory=' + str(self.source).replace('\\', '/'), '-C', str(self.source), *args], stderr=subprocess.STDOUT)

    def commit(self):
        self.git('add', '--', 'output', 'docs'); self.git('commit', '-m', 'synthetic source')

    def test_offline_direct_reference_and_pinned_history(self):
        s.run(self.source, self.target)
        page = (self.target / s.TARGET).read_text(encoding='utf-8')
        self.assertIn('references/docs/reference.md#part', page)
        reference = (self.target / 'docs/design/references/docs/reference.md').read_text(encoding='utf-8')
        self.assertIn('/blob/' + self.git('rev-parse', 'HEAD').decode().strip() + '/docs/deep.md', reference)
        self.assertEqual('current', s.run(self.source, self.target, True)['status'])
        self.assertEqual('unchanged', s.run(self.source, self.target)['status'])

    def test_source_update_is_detected_and_propagated(self):
        s.run(self.source, self.target)
        p = self.source / s.SOURCE; p.write_text(p.read_text(encoding='utf-8').replace('共同目标', '新的目标'), encoding='utf-8')
        with self.assertRaises(s.SyncError): s.run(self.source, self.target)
        self.commit()
        with self.assertRaises(s.SyncError): s.run(self.source, self.target, True)
        s.run(self.source, self.target)
        self.assertIn('新的目标', (self.target / s.TARGET).read_text(encoding='utf-8'))

    def test_local_edit_is_not_overwritten(self):
        s.run(self.source, self.target)
        p = self.target / s.TARGET; p.write_text('a colleague changed this', encoding='utf-8')
        with self.assertRaises(s.SyncError): s.run(self.source, self.target)
        self.assertEqual('a colleague changed this', p.read_text(encoding='utf-8'))

    def test_unowned_copy_is_not_overwritten(self):
        p = self.target / s.TARGET; p.parent.mkdir(parents=True); p.write_text('existing')
        with self.assertRaises(s.SyncError): s.run(self.source, self.target)
        self.assertEqual('existing', p.read_text())

    def test_missing_source_link_fails_before_writing(self):
        (self.source / 'docs/reference.md').unlink()
        with self.assertRaises(s.SyncError): s.run(self.source, self.target)
        self.assertFalse((self.target / s.TARGET).exists())

    def test_interruption_has_explicit_resumable_receipt(self):
        original = s.atomic
        def fail_manifest(path, data):
            if path.name == 'SOURCE.json': raise OSError('simulated interruption')
            original(path, data)
        with patch.object(s, 'atomic', fail_manifest):
            with self.assertRaises(OSError): s.run(self.source, self.target)
        with self.assertRaises(s.SyncError): s.run(self.source, self.target, True)
        self.assertEqual('resumed', s.run(self.source, self.target, resume=True)['status'])
        self.assertEqual('current', s.run(self.source, self.target, True)['status'])

    def test_deep_reference_must_exist_in_pinned_commit(self):
        self.git('rm', '--cached', 'docs/deep.md')
        self.git('commit', '-m', 'untrack deep reference')
        self.assertTrue((self.source / 'docs/deep.md').exists())
        with self.assertRaises(s.SyncError): s.run(self.source, self.target)
        self.assertFalse((self.target / s.TARGET).exists())


if __name__ == '__main__': unittest.main()
