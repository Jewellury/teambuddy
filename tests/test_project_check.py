import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("project_check", Path(__file__).parents[1] / "tools/project_check.py")
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)


class ProjectCheckTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "legacy"
        self.root.mkdir()
        self.run_git("init")
        self.run_git("config", "user.name", "Checker test")
        self.run_git("config", "user.email", "checker@example.invalid")
        self.run_git("config", "core.autocrlf", "false")
        self.write(".gitignore", ".local/\n__pycache__/\n")
        self.write("README.md", "# Legacy\n[Current](docs/CURRENT.md)\n")
        self.write("AGENTS.md", "# Rules\nPreserve legacy layout.\n")
        self.write("docs/CURRENT.md", "# CURRENT\nproject_id: TASE-006\nactive_task: first\n\n历史回查从这里开始\n\n## 当前接续：旧轮次\nactive_task: obsolete\n")
        self.write("docs/notes.md", "baseline notes\n")
        self.profile = {"schema": "team-project-check-profile/v1", "project_id": "TASE-006",
                        "entries": {"rules": "AGENTS.md", "readme": "README.md", "current": "docs/CURRENT.md"},
                        "current_history_marker": "历史回查从这里开始"}
        self.profile_name = "project-check.json"
        self.write_profile()
        self.run_git("add", "--", ".gitignore", "README.md", "AGENTS.md", "docs/CURRENT.md", "docs/notes.md", self.profile_name)
        self.run_git("commit", "-m", "baseline")
        self.baseline = self.run_git("rev-parse", "HEAD").strip()

    def write(self, name, content):
        target = self.root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")

    def write_profile(self):
        self.write(self.profile_name, json.dumps(self.profile, ensure_ascii=False))

    def run_git(self, *args):
        result = subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, check=False)
        self.assertEqual(0, result.returncode, result.stderr.decode("utf-8", "replace"))
        return result.stdout.decode("utf-8").strip()

    def codes(self, result):
        return {i["code"] for i in result["issues"]}

    def enter(self, paths=("docs/notes.md",)):
        result = c.enter(self.root, self.profile_name, paths=paths)
        self.assertNotEqual("blocked", result["status"], result)
        return result

    def rebuild(self):
        plan = c.repair(self.root, self.profile_name)
        return c.repair(self.root, self.profile_name, True, plan["plan_id"])

    def save(self, paths, **kwargs):
        return c.save(self.root, self.profile_name, paths, **kwargs)

    def test_html_search_text_is_not_a_link_but_real_missing_href_is_blocked(self):
        self.enter(paths=("map.html",))
        self.write("map.html", '<div data-search="[background](absent.md)">Text</div>'
                   '<!-- <a href="comment-missing.md"> -->'
                   '<script>const x = "[note](script-missing.md)";</script>'
                   '<a href="docs/notes.md">real source</a>')
        self.run_git("add", "map.html")
        result = self.save(["map.html"])
        self.assertNotEqual("blocked", result["status"], result)
        self.write("map.html", '<a href="actual-missing.md">missing source</a>')
        self.run_git("add", "map.html")
        result = self.save(["map.html"])
        self.assertIn("delivery_missing", self.codes(result))

    def test_legacy_identity_history_and_repeated_entry_preserve_baseline(self):
        first = self.enter()
        self.assertEqual("TASE-006", first["project_id"])
        self.assertIn("historical_current_heading", self.codes(first))
        self.assertNotIn("obsolete", first["context"][0]["excerpt"])
        self.assertEqual("unknown", first["coverage"]["semantics"])
        self.write("docs/notes.md", "changed\n")
        second = self.enter()
        self.assertTrue(second["receipt_reused"])
        self.assertEqual(self.baseline, second["baseline_head"])
        base = c.cache_dir(self.root, self.profile_name)
        receipt = c.receipt_read(self.root, base)
        self.assertNotEqual(c.snapshot(self.root)["files"], receipt["baseline"]["files"])
        with self.assertRaisesRegex(c.CheckError, "no successful"):
            c.enter(self.root, self.profile_name, True)

    def test_enter_repair_save_gate_and_actual_commit(self):
        self.enter()
        self.write("docs/CURRENT.md", "# CURRENT\nproject_id: TASE-006\nactive_task: second\n\n历史回查从这里开始\n")
        stale = self.save(["docs/CURRENT.md"], delivery="worktree")
        self.assertIn("context_stale", self.codes(stale))
        plan = c.repair(self.root, self.profile_name)
        self.assertEqual("preview", plan["action"])
        applied = c.repair(self.root, self.profile_name, True, plan["plan_id"])
        self.assertEqual("applied", applied["action"])
        again = c.repair(self.root, self.profile_name, True, plan["plan_id"])
        self.assertEqual("unchanged", again["action"])
        self.assertIn("delivery_stale", self.codes(self.save(["docs/CURRENT.md"])))
        self.run_git("add", "--", "docs/CURRENT.md")
        saved = self.save(["docs/CURRENT.md"])
        self.assertNotEqual("blocked", saved["status"], saved)
        self.assertNotEqual("blocked", c.gate(self.root, self.profile_name)["status"])
        self.run_git("commit", "-m", "current update")
        head = self.run_git("rev-parse", "HEAD")
        committed = self.save(["docs/CURRENT.md"], delivery="commit", commit=head)
        self.assertNotEqual("blocked", committed["status"], committed)
        renewed = c.enter(self.root, self.profile_name, True)
        self.assertEqual(head, renewed["baseline_head"])

    def test_broken_links_and_required_files_report_sources(self):
        self.write("README.md", "[missing](docs/no-such-file.md)\n")
        (self.root / "AGENTS.md").unlink()
        result = c.enter(self.root, self.profile_name)
        self.assertEqual("blocked", result["status"])
        self.assertTrue({"broken_link", "missing_file"} <= self.codes(result))
        self.assertIn("README.md", [i["source"] for i in result["issues"]])

    def test_unstaged_dependency_cannot_fill_index_or_commit_gap(self):
        self.enter()
        self.write("README.md", "[new](docs/new.md)\n")
        self.write("docs/new.md", "new\n")
        self.rebuild()
        self.run_git("add", "--", "README.md")
        result = self.save(["README.md", "docs/new.md"])
        self.assertIn("delivery_missing", self.codes(result))
        self.run_git("commit", "-m", "incomplete example")
        head = self.run_git("rev-parse", "HEAD")
        result = self.save(["README.md", "docs/new.md"], delivery="commit", commit=head)
        self.assertIn("delivery_missing", self.codes(result))

    def test_same_M_status_new_content_outside_scope_is_detected(self):
        self.write("docs/notes.md", "preexisting writer content\n")
        self.enter()
        self.write("docs/notes.md", "different writer content\n")
        self.write("change.txt", "our content\n")
        self.run_git("add", "--", "change.txt")
        result = self.save(["change.txt"])
        self.assertIn("outside_scope_content", self.codes(result))

    def test_unchanged_preexisting_dirty_file_does_not_require_clean_repository(self):
        self.write("docs/notes.md", "preexisting writer content\n")
        self.enter()
        self.write("change.txt", "our content\n")
        self.run_git("add", "--", "change.txt")
        result = self.save(["change.txt"])
        self.assertNotEqual("blocked", result["status"], result)
        self.assertIn(" M docs/notes.md", " " + self.run_git("status", "--short"))

    def test_preexisting_same_path_needs_explicit_scoped_acknowledgement(self):
        self.write("docs/notes.md", "prior content\n")
        self.enter()
        self.write("docs/notes.md", "merged known prior and our content\n")
        self.run_git("add", "--", "docs/notes.md")
        self.assertIn("preexisting_scope", self.codes(self.save(["docs/notes.md"])))
        result = self.save(["docs/notes.md"], include_existing=["docs/notes.md"])
        self.assertNotEqual("blocked", result["status"], result)

    def test_undeclared_tracked_and_untracked_contents_are_not_read(self):
        self.write("private.bin", "unreviewed private contents")
        original_open = Path.open
        forbidden = {self.root / "private.bin", self.root / "docs/notes.md"}
        def guarded_open(path, *args, **kwargs):
            if path in forbidden:
                self.fail("Checker read undeclared content: " + str(path))
            return original_open(path, *args, **kwargs)
        with patch.object(Path, "open", guarded_open):
            result = c.enter(self.root, self.profile_name)
            base = c.cache_dir(self.root, self.profile_name)
            receipt = c.receipt_read(self.root, base)
            self.assertNotIn("sha256", receipt["baseline"]["files"]["private.bin"])
            self.assertNotIn("sha256", receipt["baseline"]["files"]["docs/notes.md"])
            c.repair(self.root, self.profile_name)
        self.assertNotEqual("blocked", result["status"], result)
        self.assertEqual("metadata_only_content_unknown", result["coverage"]["content_fingerprints"]["outside_scope"])

    def test_late_claimed_existing_file_requires_acknowledgement_and_unknown(self):
        c.enter(self.root, self.profile_name)
        self.write("docs/notes.md", "late claimed content\n")
        self.run_git("add", "--", "docs/notes.md")
        result = self.save(["docs/notes.md"])
        self.assertIn("missing_content_baseline", self.codes(result))
        self.assertTrue(any("No entry-time" in note for note in result["unknown"]))
        accepted = self.save(["docs/notes.md"], include_existing=["docs/notes.md"])
        self.assertNotEqual("blocked", accepted["status"], accepted)
        self.assertTrue(any("No entry-time" in note for note in accepted["unknown"]))

    def test_outside_metadata_change_is_a_warning_not_a_content_claim(self):
        c.enter(self.root, self.profile_name)
        self.write("docs/notes.md", "outside change\n")
        self.write("change.txt", "new work\n")
        self.run_git("add", "--", "change.txt")
        result = self.save(["change.txt"])
        self.assertNotEqual("blocked", result["status"], result)
        self.assertIn("outside_scope_metadata", self.codes(result))
        self.assertNotIn("outside_scope_content", self.codes(result))

    def test_minus_text_requires_byte_equality_at_entry_and_delivery(self):
        self.write(".gitattributes", "*.txt -text\n")
        self.write("wire.txt", "A\nB\n")
        self.run_git("add", "--", ".gitattributes", "wire.txt")
        self.run_git("commit", "-m", "byte-sensitive input")
        self.enter(paths=["wire.txt"])
        (self.root / "wire.txt").write_bytes(b"A\r\nB\r\n")
        result = self.save(["wire.txt"])
        self.assertIn("delivery_stale", self.codes(result))
        self.run_git("add", "--", "wire.txt")
        self.assertNotEqual("blocked", self.save(["wire.txt"])["status"])
        self.run_git("commit", "-m", "byte change")
        self.save(["wire.txt"], delivery="commit", commit=self.run_git("rev-parse", "HEAD"))
        # A fresh entry must identify a pre-existing EOL-only modification too.
        c.enter(self.root, self.profile_name, True, ["wire.txt"])
        (self.root / "wire.txt").write_bytes(b"A\nB\n")
        result = self.save(["wire.txt"])
        self.assertIn("delivery_stale", self.codes(result))

    def test_normal_git_text_eol_conversion_is_supported_without_filters(self):
        self.write(".gitattributes", "*.txt text eol=crlf\n")
        self.write("wire.txt", "A\nB\n")
        self.run_git("add", "--", ".gitattributes", "wire.txt")
        self.run_git("commit", "-m", "text input")
        (self.root / "wire.txt").write_bytes(b"A\r\nB\r\n")
        result = self.enter(paths=["wire.txt"])
        self.assertNotIn("wire.txt", result["known_modified"])
        self.assertNotEqual("blocked", self.save(["wire.txt"])["status"])
        self.assertNotEqual("blocked", c.gate(self.root, self.profile_name)["status"])
        info = self.root / ".git/info/attributes"
        info.write_text("*.txt -text\n", encoding="utf-8")
        with self.assertRaisesRegex(c.CheckError, "normalization policy"):
            c.gate(self.root, self.profile_name)
        self.assertIn("delivery_stale", self.codes(self.save(["wire.txt"])))

    def test_minus_text_preexisting_EOL_difference_is_known_modified(self):
        self.write(".gitattributes", "*.txt -text\n")
        self.write("wire.txt", "A\nB\n")
        self.run_git("add", "--", ".gitattributes", "wire.txt")
        self.run_git("commit", "-m", "binary text fixture")
        (self.root / "wire.txt").write_bytes(b"A\r\nB\r\n")
        result = self.enter(paths=["wire.txt"])
        self.assertIn("wire.txt", result["known_modified"])

    def test_unrelated_preexisting_staged_content_is_not_silently_delivered(self):
        self.write("docs/notes.md", "another task staged\n")
        self.run_git("add", "--", "docs/notes.md")
        self.enter()
        self.write("change.txt", "our content\n")
        self.run_git("add", "--", "change.txt")
        self.assertIn("delivery_outside_scope", self.codes(self.save(["change.txt"])))

    def test_profile_cannot_execute_commands_or_escape(self):
        self.profile["repair_command"] = "touch should-not-exist"
        self.write_profile()
        with self.assertRaises(c.CheckError):
            c.enter(self.root, self.profile_name)
        self.profile.pop("repair_command")
        self.profile["entries"]["current"] = "../outside.md"
        self.write_profile()
        with self.assertRaises(c.CheckError):
            c.enter(self.root, self.profile_name)
        self.assertFalse((self.root / "should-not-exist").exists())

    def test_escaping_and_file_uri_links_are_not_read(self):
        self.write("README.md", "[outside](../secret.md)\n[local](file:///private/secret.md)\n")
        result = c.enter(self.root, self.profile_name)
        self.assertTrue({"unsafe_path", "nonportable_link"} <= self.codes(result))

    def test_symlink_entry_is_refused_without_reading_target(self):
        target = Path(self.tmp.name) / "private.md"
        target.write_text("private content", encoding="utf-8")
        (self.root / "AGENTS.md").unlink()
        try:
            os.symlink(target, self.root / "AGENTS.md")
        except OSError:
            self.skipTest("OS does not grant symlink creation; mocked junction case covers branch")
        result = c.enter(self.root, self.profile_name)
        self.assertIn("unsafe_path", self.codes(result))
        self.assertNotIn("private content", json.dumps(result))

    def test_reparse_point_guard_refuses_before_file_read(self):
        original = c.linked
        with patch.object(c, "linked", side_effect=lambda p: p.name == "AGENTS.md" or original(p)):
            result = c.enter(self.root, self.profile_name)
        self.assertIn("unsafe_path", self.codes(result))

    @unittest.skipUnless(os.name == "nt", "Windows junction test")
    def test_real_windows_junction_is_not_followed(self):
        import _winapi
        target = Path(self.tmp.name) / "outside"
        target.mkdir()
        (target / "secret.md").write_text("private junction content", encoding="utf-8")
        junction = self.root / "external"
        _winapi.CreateJunction(str(target), str(junction))
        try:
            self.profile["entries"]["rules"] = "external/secret.md"
            self.write_profile()
            result = c.enter(self.root, self.profile_name)
            self.assertIn("unsafe_path", self.codes(result))
            self.assertNotIn("private junction content", json.dumps(result))
        finally:
            os.rmdir(junction)  # Remove this test's known junction, never its target.
        self.assertEqual("private junction content", (target / "secret.md").read_text())

    def test_repair_refuses_unowned_or_tampered_cache(self):
        base = c.cache_dir(self.root, self.profile_name)
        self.write(base + "/context.json", "human notes")
        with self.assertRaises(c.CheckError):
            self.enter()
        self.assertEqual("human notes", (self.root / base / "context.json").read_text())
        (self.root / base / "context.json").unlink()
        self.enter()
        self.write(base + "/context.json", "human changed generated output")
        with self.assertRaises(c.CheckError):
            c.repair(self.root, self.profile_name)

    def test_repair_rejects_source_index_profile_target_and_receipt_drift(self):
        self.enter()
        for mutation in ("source", "index", "profile", "target", "receipt"):
            with self.subTest(mutation=mutation):
                plan = c.repair(self.root, self.profile_name)
                base = c.cache_dir(self.root, self.profile_name)
                target = {"source": "docs/notes.md", "index": "docs/notes.md", "profile": self.profile_name,
                          "target": base + "/context.json", "receipt": base + "/receipt.json"}[mutation]
                original = (self.root / target).read_bytes()
                if mutation == "profile":
                    data = dict(self.profile); data["related_paths"] = ["docs/notes.md"]
                    self.write(target, json.dumps(data))
                else:
                    self.write(target, original.decode("utf-8") + "\nchanged\n")
                if mutation == "index":
                    self.run_git("add", "--", target)
                    (self.root / target).write_bytes(original)
                with self.assertRaises(c.CheckError):
                    c.repair(self.root, self.profile_name, True, plan["plan_id"])
                (self.root / target).write_bytes(original)
                if mutation == "index":
                    self.run_git("add", "--", target)

    def test_lock_and_journal_are_preserved(self):
        self.enter()
        base = c.cache_dir(self.root, self.profile_name)
        for name in (base + "/check.lock", base + "/repair-journal.json"):
            self.write(name, "owned by original writer")
            with self.assertRaises(c.CheckError):
                c.repair(self.root, self.profile_name)
            self.assertEqual("owned by original writer", (self.root / name).read_text())
            (self.root / name).unlink()
        self.write(".local/method-install.lock", "installer evidence")
        result = self.save(["docs/notes.md"])
        self.assertIn("writer_locks", self.codes(result))
        self.assertTrue((self.root / ".local/method-install.lock").exists())

    def test_interrupted_repair_keeps_journal_and_refuses_retry(self):
        self.enter()
        self.write("docs/CURRENT.md", "project_id: TASE-006\nactive_task: new\n历史回查从这里开始\n")
        plan = c.repair(self.root, self.profile_name)
        original = c.atomic
        def interrupted(root, name, data):
            if name.endswith("/receipt.json"):
                raise OSError("simulated interruption")
            original(root, name, data)
        with patch.object(c, "atomic", side_effect=interrupted):
            with self.assertRaises(OSError):
                c.repair(self.root, self.profile_name, True, plan["plan_id"])
        base = c.cache_dir(self.root, self.profile_name)
        self.assertTrue((self.root / base / "repair-journal.json").exists())
        with self.assertRaises(c.CheckError):
            c.repair(self.root, self.profile_name)

    def test_gate_is_readonly_and_rejects_drift_and_worktree_only_save(self):
        self.enter()
        self.save(["docs/notes.md"], delivery="worktree")
        with self.assertRaises(c.CheckError):
            c.gate(self.root, self.profile_name)
        self.save(["docs/notes.md"])
        base = c.cache_dir(self.root, self.profile_name)
        before = {p.name: p.read_bytes() for p in (self.root / base).iterdir()}
        c.gate(self.root, self.profile_name)
        self.assertEqual(before, {p.name: p.read_bytes() for p in (self.root / base).iterdir()})
        self.write("docs/notes.md", "drift after saved receipt\n")
        with self.assertRaisesRegex(c.CheckError, "changed after save"):
            c.gate(self.root, self.profile_name)
        with self.assertRaisesRegex(c.CheckError, "changed after the last save"):
            c.enter(self.root, self.profile_name, True)

    def test_preexisting_dirty_entry_cannot_supply_uncommitted_context(self):
        self.write("docs/CURRENT.md", "project_id: TASE-006\nactive_task: only in worktree\n历史回查从这里开始\n")
        self.enter()
        self.write("change.txt", "independent change\n")
        self.run_git("add", "--", "change.txt")
        result = self.save(["change.txt"])
        self.assertIn("delivery_entry_stale", self.codes(result))

    def test_explicit_deletion_can_be_saved_without_deleting_unknown_files(self):
        self.enter()
        (self.root / "docs/notes.md").unlink()
        self.run_git("add", "--", "docs/notes.md")
        result = self.save(["docs/notes.md"])
        self.assertNotEqual("blocked", result["status"], result)

    def test_cli_reports_machine_coverage_and_does_not_write_package_pycache(self):
        script = Path(c.__file__)
        before = set(script.parent.rglob("*"))
        result = subprocess.run([sys.executable, str(script), "enter", "--repo", str(self.root), "--profile", self.profile_name],
                                capture_output=True, check=False)
        self.assertEqual(0, result.returncode, result.stderr)
        parsed = json.loads(result.stdout)
        self.assertEqual("unknown", parsed["coverage"]["shared_acceptance"])
        self.assertEqual(before, set(script.parent.rglob("*")))

    def test_installed_method_package_survives_actual_execution_and_detects_tamper(self):
        method_spec = importlib.util.spec_from_file_location("methods_fixture", Path(c.__file__).parent / "methods.py")
        methods = importlib.util.module_from_spec(method_spec)
        method_spec.loader.exec_module(methods)
        source = Path(self.tmp.name) / "method-source"
        source.mkdir()
        (source / "VERSION").write_text("0.2.0\n", encoding="utf-8")
        (source / "release-spec.json").write_text(json.dumps({"include": ["VERSION", "skills", "tools"]}), encoding="utf-8")
        (source / "tools").mkdir()
        (source / "tools/project_check.py").write_bytes(Path(c.__file__).read_bytes())
        for number in range(10):
            skill = source / "skills" / ("skill-" + str(number)) / "SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_text("---\nname: skill-" + str(number) + "\ndescription: Test method\n---\n", encoding="utf-8")
        package = Path(self.tmp.name) / "package"
        methods.build(source, package)
        methods.install(package, self.root)
        self.profile["methods"] = {"adoption": ".team-governance/adoption.json", "expected_version": "0.2.0"}
        self.write_profile()
        self.run_git("add", "--", self.profile_name, ".team-governance", ".agents")
        self.run_git("commit", "-m", "method adoption fixture")
        installed = self.root / ".team-governance/versions/0.2.0"
        result = subprocess.run([sys.executable, str(installed / "tools/project_check.py"), "enter", "--repo", str(self.root), "--profile", self.profile_name],
                                capture_output=True, check=False)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertEqual("0.2.0", methods.verify(installed)["version"])
        parsed = json.loads(result.stdout)
        self.assertEqual("declared_package_and_entries_verified", parsed["coverage"]["methods"])
        (installed / "unknown.txt").write_text("manual addition", encoding="utf-8")
        report = c.enter(self.root, self.profile_name)
        self.assertIn("method_manifest", self.codes(report))


if __name__ == "__main__":
    unittest.main()
