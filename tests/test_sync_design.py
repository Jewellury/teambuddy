import importlib.util
from contextlib import redirect_stdout
import io
import json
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

    def drop_reference(self):
        page = self.source / s.SOURCE
        page.write_text('<html><h1 id="goal">共同目标</h1><a href="#goal">目标</a></html>', encoding='utf-8')
        self.commit()

    def add_blueprint(self):
        rel = next(iter(s.HTML_REFERENCES))
        blueprint = self.source / rel
        blueprint.parent.mkdir(parents=True)
        blueprint.write_text('<html><h1 id="arc">架构</h1><a href="#arc">本页</a>'
                             '<a HREF = "../../reference.md#part">依据</a>'
                             '<a href="../../other.html#deep">深层页面</a>'
                             '<a href="https://example.invalid/manual#x">外部</a></html>', encoding='utf-8')
        (self.source / 'docs/other.html').write_text('<p id="deep">原始深层资料</p>', encoding='utf-8')
        (self.source / s.SOURCE).write_text('<html><a href="../' + rel + '#arc">17号</a></html>', encoding='utf-8')
        self.commit()
        return rel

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

    def test_allowlisted_html_is_offline_and_nested_links_are_pinned(self):
        rel = self.add_blueprint()
        s.run(self.source, self.target)
        revision = self.git('rev-parse', 'HEAD').decode().strip()
        page = (self.target / s.TARGET).read_text(encoding='utf-8')
        copy = self.target / s.REFERENCES / rel
        rendered = copy.read_text(encoding='utf-8')
        self.assertIn('references/' + rel + '#arc', page)
        self.assertIn('href="#arc"', rendered)
        self.assertIn('/blob/' + revision + '/docs/reference.md#part', rendered)
        self.assertIn('/blob/' + revision + '/docs/other.html#deep', rendered)
        self.assertIn('href="https://example.invalid/manual#x"', rendered)
        self.assertFalse((self.target / s.REFERENCES / 'docs/other.html').exists())
        manifest = json.loads((self.target / s.MANIFEST).read_text(encoding='utf-8'))
        self.assertEqual(s.digest((self.source / rel).read_bytes()), manifest['source_files'][rel])
        self.assertEqual(s.digest(copy.read_bytes()), manifest['generated_files'][s.REFERENCES + '/' + rel])
        self.assertEqual('current', s.run(self.source, self.target, check=True)['status'])

    def test_other_html_assets_still_require_an_explicit_rule(self):
        (self.source / 'docs/other.html').write_text('<html>another document</html>', encoding='utf-8')
        (self.source / s.SOURCE).write_text('<a href="../docs/other.html">other</a>', encoding='utf-8')
        self.commit()
        with self.assertRaisesRegex(s.SyncError, 'explicit sync rule'):
            s.run(self.source, self.target)
        self.assertFalse((self.target / s.TARGET).exists())

    def test_uncommitted_blueprint_change_is_not_mirrored(self):
        rel = self.add_blueprint()
        (self.source / rel).write_text('<html>uncommitted edit</html>', encoding='utf-8')
        with self.assertRaisesRegex(s.SyncError, 'Commit design source changes'):
            s.run(self.source, self.target)
        self.assertFalse((self.target / s.TARGET).exists())

    def test_dropped_reference_requires_explicit_prune(self):
        s.run(self.source, self.target)
        original_manifest = (self.target / s.MANIFEST).read_bytes()
        self.drop_reference()
        with self.assertRaisesRegex(s.SyncError, 'Source dropped a reference'):
            s.run(self.source, self.target)
        self.assertTrue((self.target / s.REFERENCES / 'docs/reference.md').is_file())
        self.assertEqual(original_manifest, (self.target / s.MANIFEST).read_bytes())
        self.assertFalse((self.target / 'docs/design/SYNC_PENDING.json').exists())

    def test_explicit_cli_prune_removes_only_owned_obsolete_files(self):
        s.run(self.source, self.target)
        unknown = self.target / s.REFERENCES / 'colleague.md'
        unknown.write_text('independent file', encoding='utf-8')
        self.drop_reference()
        with redirect_stdout(io.StringIO()) as stdout:
            result = s.main(['sync', '--source-root', str(self.source), '--target-root', str(self.target),
                             '--prune-obsolete-references'])
        self.assertEqual(0, result)
        self.assertEqual('synced', json.loads(stdout.getvalue())['status'])
        self.assertFalse((self.target / s.REFERENCES / 'docs/reference.md').exists())
        self.assertEqual('independent file', unknown.read_text(encoding='utf-8'))
        manifest = json.loads((self.target / s.MANIFEST).read_text(encoding='utf-8'))
        self.assertNotIn(s.REFERENCES + '/docs/reference.md', manifest['generated_files'])
        self.assertEqual('current', s.run(self.source, self.target, check=True)['status'])

    def test_check_never_prunes_even_with_flag(self):
        s.run(self.source, self.target)
        self.drop_reference()
        with self.assertRaises(s.SyncError):
            s.run(self.source, self.target, check=True, prune_obsolete_references=True)
        self.assertTrue((self.target / s.REFERENCES / 'docs/reference.md').exists())
        self.assertFalse((self.target / 'docs/design/SYNC_PENDING.json').exists())

    def test_manually_edited_obsolete_reference_is_preserved(self):
        s.run(self.source, self.target)
        obsolete = self.target / s.REFERENCES / 'docs/reference.md'
        obsolete.write_text('a colleague changed this', encoding='utf-8')
        self.drop_reference()
        with self.assertRaises(s.SyncError):
            s.run(self.source, self.target, prune_obsolete_references=True)
        self.assertEqual('a colleague changed this', obsolete.read_text(encoding='utf-8'))
        self.assertFalse((self.target / 'docs/design/SYNC_PENDING.json').exists())

    def test_manifest_entry_outside_reference_directory_cannot_be_pruned(self):
        s.run(self.source, self.target)
        outside = self.target / 'docs/colleague.md'
        outside.write_text('must remain', encoding='utf-8')
        manifest_path = self.target / s.MANIFEST
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        manifest['generated_files']['docs/colleague.md'] = s.digest(outside.read_bytes())
        manifest_path.write_text(json.dumps(manifest), encoding='utf-8')
        self.drop_reference()
        with self.assertRaisesRegex(s.SyncError, 'outside the reading-copy directory'):
            s.run(self.source, self.target, prune_obsolete_references=True)
        self.assertEqual('must remain', outside.read_text(encoding='utf-8'))
        self.assertTrue((self.target / s.REFERENCES / 'docs/reference.md').exists())

    def test_prune_rejects_parent_traversal_paths(self):
        with self.assertRaisesRegex(s.SyncError, 'Unsafe path'):
            s.obsolete_reference_paths(self.target, {s.REFERENCES + '/../outside.md': 'unused'})

    def test_resume_after_prune_and_before_manifest_commit(self):
        s.run(self.source, self.target)
        self.drop_reference()
        original = s.atomic
        def fail_manifest(path, data):
            if path.name == 'SOURCE.json': raise OSError('interrupted after deletion')
            original(path, data)
        with patch.object(s, 'atomic', fail_manifest):
            with self.assertRaises(OSError):
                s.run(self.source, self.target, prune_obsolete_references=True)
        self.assertFalse((self.target / s.REFERENCES / 'docs/reference.md').exists())
        pending = json.loads((self.target / 'docs/design/SYNC_PENDING.json').read_text(encoding='utf-8'))
        self.assertIn(s.REFERENCES + '/docs/reference.md', pending['obsolete_references'])
        self.assertEqual('resumed', s.run(self.source, self.target, resume=True)['status'])
        self.assertEqual('current', s.run(self.source, self.target, check=True)['status'])
        self.assertFalse((self.target / 'docs/design/SYNC_PENDING.json').exists())

    def test_resume_preserves_reference_edited_after_interruption(self):
        s.run(self.source, self.target)
        self.drop_reference()
        with patch.object(s, 'remove_obsolete_references', side_effect=OSError('before deletion')):
            with self.assertRaises(OSError):
                s.run(self.source, self.target, prune_obsolete_references=True)
        obsolete = self.target / s.REFERENCES / 'docs/reference.md'
        obsolete.write_text('new independent edit', encoding='utf-8')
        with self.assertRaisesRegex(s.SyncError, 'changed locally'):
            s.run(self.source, self.target, resume=True)
        self.assertEqual('new independent edit', obsolete.read_text(encoding='utf-8'))
        self.assertTrue((self.target / 'docs/design/SYNC_PENDING.json').is_file())

    def test_resume_completes_partially_deleted_reference_set(self):
        (self.source / 'docs/second.md').write_text('second reference', encoding='utf-8')
        page = self.source / s.SOURCE
        page.write_text(page.read_text(encoding='utf-8') + '<a href="../docs/second.md">second</a>', encoding='utf-8')
        self.commit()
        s.run(self.source, self.target)
        self.drop_reference()
        original = s.remove_obsolete_references
        def remove_one_then_fail(target, obsolete):
            name = next(iter(obsolete))
            original(target, {name: obsolete[name]})
            raise OSError('interrupted between deletions')
        with patch.object(s, 'remove_obsolete_references', remove_one_then_fail):
            with self.assertRaises(OSError):
                s.run(self.source, self.target, prune_obsolete_references=True)
        files = [self.target / s.REFERENCES / 'docs' / name for name in ['reference.md', 'second.md']]
        self.assertEqual(1, sum(p.exists() for p in files))
        with self.assertRaisesRegex(s.SyncError, 'Check cannot resume'):
            s.run(self.source, self.target, check=True, resume=True)
        self.assertEqual(1, sum(p.exists() for p in files))
        self.assertEqual('resumed', s.run(self.source, self.target, resume=True)['status'])
        self.assertFalse(any(p.exists() for p in files))
        self.assertEqual('current', s.run(self.source, self.target, check=True)['status'])

    def test_resume_refuses_removal_missing_from_journal(self):
        s.run(self.source, self.target)
        self.drop_reference()
        with patch.object(s, 'remove_obsolete_references', side_effect=OSError('before deletion')):
            with self.assertRaises(OSError):
                s.run(self.source, self.target, prune_obsolete_references=True)
        journal = self.target / 'docs/design/SYNC_PENDING.json'
        pending = json.loads(journal.read_text(encoding='utf-8'))
        pending.pop('obsolete_references')
        journal.write_text(json.dumps(pending), encoding='utf-8')
        with self.assertRaisesRegex(s.SyncError, 'does not authorize'):
            s.run(self.source, self.target, resume=True)
        self.assertTrue((self.target / s.REFERENCES / 'docs/reference.md').is_file())


if __name__ == '__main__': unittest.main()
