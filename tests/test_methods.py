import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('methods', Path(__file__).parents[1] / 'tools/methods.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)


class MethodReleaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.root = self.base / 'source'
        self.root.mkdir()
        (self.root / 'VERSION').write_text('0.1.0\n', encoding='utf-8')
        (self.root / 'release-spec.json').write_text(json.dumps({'include': ['VERSION', 'skills', 'norms']}), encoding='utf-8')
        (self.root / 'norms').mkdir()
        (self.root / 'norms/rule.md').write_text('共享规则', encoding='utf-8')
        for i in range(10):
            skill = self.root / f'skills/skill-{i}/SKILL.md'
            skill.parent.mkdir(parents=True)
            skill.write_text(f'---\nname: skill-{i}\ndescription: 测试方法{i}\n---\n[规则](../../norms/rule.md)\n', encoding='utf-8')
        self.package = self.base / 'package'
        self.target = self.base / '用户项目'

    def build(self):
        return m.build(self.root, self.package)

    def test_self_contained_package_installs_and_rolls_back(self):
        self.build()
        m.install(self.package, self.target)
        old = (self.target / '.agents/skills/skill-0/SKILL.md').read_bytes()
        adoption = self.target / '.team-governance/adoption.json'
        state = m.read_json(adoption); state['exceptions'] = ['keep legacy CURRENT']
        adoption.write_bytes(m.encoded(state))
        (self.root / 'VERSION').write_text('0.2.0\n')
        p2 = self.base / 'package2'; m.build(self.root, p2); m.install(p2, self.target)
        self.assertIn('0.2.0', (self.target / '.agents/skills/skill-0/SKILL.md').read_text(encoding='utf-8'))
        m.install(self.target / '.team-governance/versions/0.1.0', self.target, 'rollback')
        self.assertEqual(old, (self.target / '.agents/skills/skill-0/SKILL.md').read_bytes())
        self.assertEqual(['keep legacy CURRENT'], m.read_json(adoption)['exceptions'])
        self.assertEqual(3, len(m.read_json(adoption)['history']))

    def test_staging_collision_preserves_existing_directory(self):
        class FixedName:
            hex = 'collision'
        existing = self.base / '.release-collision'
        existing.mkdir()
        sentinel = existing / 'sentinel'
        sentinel.write_bytes(b'other writer')
        with patch.object(m.uuid, 'uuid4', return_value=FixedName()):
            with self.assertRaises(FileExistsError): m.package_staging(self.base, '.release-')
        self.assertEqual(b'other writer', sentinel.read_bytes())

    def test_staging_is_unique_and_build_leaves_no_partial_directory(self):
        first = m.package_staging(self.base, '.release-')
        second = m.package_staging(self.base, '.release-')
        self.assertNotEqual(first, second)
        first.rmdir(); second.rmdir()
        self.build()
        self.assertFalse(list(self.base.glob('.release-*')))
        self.assertEqual('0.1.0', m.verify(self.package)['version'])

    def test_missing_reference_blocks_build(self):
        (self.root / 'norms/rule.md').unlink()
        with self.assertRaises(m.ReleaseError): self.build()
        self.assertFalse(self.package.exists())

    def test_tamper_and_unknown_extra_file_block_install(self):
        self.build()
        (self.package / 'norms/rule.md').write_text('tampered')
        with self.assertRaises(m.ReleaseError): m.install(self.package, self.target)
        self.assertFalse((self.target / '.agents').exists())

    def test_unowned_or_locally_changed_skill_is_preserved(self):
        self.build()
        p = self.target / '.agents/skills/skill-0/SKILL.md'
        p.parent.mkdir(parents=True); p.write_text('owned by someone else')
        with self.assertRaises(m.ReleaseError): m.install(self.package, self.target)
        self.assertEqual('owned by someone else', p.read_text())
        p.unlink(); m.install(self.package, self.target)
        p.write_text('local user edit')
        with self.assertRaises(m.ReleaseError): m.install(self.package, self.target)
        self.assertEqual('local user edit', p.read_text())

    def test_same_version_different_content_rejected(self):
        self.build(); m.install(self.package, self.target)
        (self.root / 'norms/rule.md').write_text('changed', encoding='utf-8')
        p2 = self.base / 'same-version'; m.build(self.root, p2)
        with self.assertRaises(m.ReleaseError): m.install(p2, self.target)

    def test_interrupted_install_can_restore_previous_entries(self):
        self.build(); m.install(self.package, self.target)
        before = (self.target / '.team-governance/adoption.json').read_bytes()
        (self.root / 'VERSION').write_text('0.2.0\n')
        p2 = self.base / 'v2'; m.build(self.root, p2)
        original = m.atomic
        def fail_second_entry(path, data):
            if str(path).replace('\\', '/').endswith('.agents/skills/skill-2/SKILL.md'):
                raise OSError('simulated write interruption')
            original(path, data)
        with patch.object(m, 'atomic', fail_second_entry):
            with self.assertRaises(OSError): m.install(p2, self.target)
        self.assertTrue((self.target / '.team-governance/install-journal.json').exists())
        m.recover(self.target)
        self.assertEqual(before, (self.target / '.team-governance/adoption.json').read_bytes())
        self.assertIn('0.1.0', (self.target / '.agents/skills/skill-0/SKILL.md').read_text(encoding='utf-8'))

    def test_recovery_refuses_independent_edit(self):
        self.build(); m.install(self.package, self.target)
        p = self.target / '.agents/skills/skill-0/SKILL.md'
        j = {'before': {'.agents/skills/skill-0/SKILL.md': p.read_text(encoding='utf-8')}, 'after_hashes': {'.agents/skills/skill-0/SKILL.md': m.sha(b'new')}}
        (self.target / '.team-governance/install-journal.json').write_bytes(m.encoded(j))
        p.write_text('independent user edit')
        with self.assertRaises(m.ReleaseError): m.recover(self.target)
        self.assertEqual('independent user edit', p.read_text())

    def test_path_escape_rejected(self):
        for name in ['../outside', 'C:/outside', '/outside', '..\\outside']:
            with self.assertRaises(m.ReleaseError): m.safe_path(self.target, name)

    def test_skill_rename_upgrade_and_rollback_remove_old_entries(self):
        self.build(); m.install(self.package, self.target)
        folder = self.root / 'skills/skill-9'; folder.rename(self.root / 'skills/skill-new')
        p = self.root / 'skills/skill-new/SKILL.md'
        p.write_text(p.read_text(encoding='utf-8').replace('name: skill-9', 'name: skill-new'), encoding='utf-8')
        (self.root / 'VERSION').write_text('0.2.0\n')
        p2 = self.base / 'renamed'; m.build(self.root, p2); m.install(p2, self.target)
        self.assertEqual(10, len(list((self.target / '.agents/skills').glob('*/SKILL.md'))))
        self.assertFalse((self.target / '.agents/skills/skill-9/SKILL.md').exists())
        m.install(self.target / '.team-governance/versions/0.1.0', self.target, 'rollback')
        self.assertFalse((self.target / '.agents/skills/skill-new/SKILL.md').exists())
        self.assertTrue((self.target / '.agents/skills/skill-9/SKILL.md').exists())

    def test_file_url_is_not_a_portable_dependency(self):
        p = self.root / 'skills/skill-0/SKILL.md'
        p.write_text(p.read_text(encoding='utf-8') + '[local](file:///C:/author/missing.md)', encoding='utf-8')
        with self.assertRaises(m.ReleaseError): self.build()


if __name__ == '__main__': unittest.main()
