"""Synthetic Git behavior tests. No external repository or service is touched."""
from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "tools/projects.py"
WORK_CANDIDATES = [SCRIPT.with_name("work.py")]
if os.environ.get("TEAM_PROJECTS_WORK_TOOL"):
    WORK_CANDIDATES.insert(0, Path(os.environ["TEAM_PROJECTS_WORK_TOOL"]))
WORK_TOOL = next((p for p in WORK_CANDIDATES if p.is_file()), None)


class ProjectBehavior(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if WORK_TOOL is None:
            raise RuntimeError("需要实际tools/work.py；设置TEAM_PROJECTS_WORK_TOOL或使用完整发布包，测试不以假schema替代。")

    def setUp(self):
        # Deliberately longer than the integration checkout which exposed MAX_PATH.
        self.base = Path(tempfile.mkdtemp(prefix=".projects-longpath-regression-", dir=Path(__file__).parent)).resolve()
        self.assertTrue(self.base.is_relative_to(Path(__file__).parent.resolve()))
        self.package = self.base / ".team-governance/versions/0.1.0"
        (self.package / "tools").mkdir(parents=True)
        self.script = self.package / "tools/projects.py"
        shutil.copyfile(SCRIPT, self.script)
        shutil.copyfile(WORK_TOOL, self.package / "tools/work.py")
        (self.package / "VERSION").write_text("0.1.0\n", encoding="utf-8")
        spec = importlib.util.spec_from_file_location("projects_under_test", self.script)
        self.projects = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.projects)
        self.parent = self.base / "parent"
        self.parent.mkdir()
        self.git(self.parent, "init", "--initial-branch=main", "--template=")
        (self.parent / ".gitignore").write_text(".local/\n/projects/*\n", encoding="utf-8")
        (self.parent / "VERSION").write_text("0.1.0\n", encoding="utf-8")
        self.write_registry([])
        self.commit(self.parent, ".gitignore", "VERSION", "PROJECTS.json")

    def tearDown(self):
        # The recursive cleanup target was resolved and checked inside this test's checkout.
        self.assertTrue(self.base.is_relative_to(Path(__file__).parent.resolve()))
        def make_writable(function, path, info):
            if isinstance(info[1], PermissionError):
                os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
                function(path)
            else:
                raise info[1]
        target = str(self.base)
        if os.name == "nt":
            target = "\\\\?\\" + target
        shutil.rmtree(target, onerror=make_writable)

    def git(self, root, *args, input=None, check=True):
        env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
        env.update(GIT_TERMINAL_PROMPT="0", GIT_OPTIONAL_LOCKS="0")
        result = subprocess.run(["git", "-c", f"safe.directory={root.as_posix()}", "-c", "user.name=Fixture",
                                 "-c", "user.email=fixture@example.invalid", "-c", "core.autocrlf=false",
                                 "-C", str(root), *args], input=input, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
        if check and result.returncode:
            self.fail(result.stderr.decode("utf-8", "replace"))
        return result

    def commit(self, root, *paths):
        self.git(root, "add", "--", *paths)
        self.git(root, "commit", "-m", "synthetic fixture")
        return self.git(root, "rev-parse", "HEAD").stdout.decode().strip()

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(self.script), *map(str, args)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            body = json.loads(result.stdout.decode("utf-8"))
        except Exception:
            self.fail(f"Non-JSON/UTF8 CLI result: {result.stdout!r}; stderr={result.stderr!r}")
        self.assertEqual(body["ok"], ok, body)
        self.assertEqual(result.returncode == 0, ok, body)
        return body

    def write_registry(self, records):
        self.projects.atomic_json(self.parent / "PROJECTS.json", {"schema": "team-projects/v2", "parent_project_id": "team-governance", "projects": records})

    def record(self, pid, url="", legacy=False):
        entries = dict(self.projects.ENTRIES)
        if legacy:
            entries.update(current="docs/00_state/CURRENT.md", decisions="docs/00_state/DECISIONS.md", work="docs/issues.json")
        return {"project_id": pid, "display_name": "合成项目", "owner": "member-a", "remote_url": url,
                "read_ref": "refs/heads/main", "checkout_rel": f"projects/{pid}", "entries": entries,
                "authority": {"mode": "legacy" if legacy else "git", "status": "local_candidate"},
                "adoption": {"version": "0.1.0", "status": "pending", "exceptions": []}}

    def child(self, pid, legacy=False):
        path = self.base / pid
        path.mkdir()
        self.git(path, "init", "--initial-branch=main", "--template=")
        record = self.record(pid, legacy=legacy)
        for key, entry in record["entries"].items():
            file = path / entry
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(f"project_id: {pid}\noriginal {key}\n" if key == "readme" else f"original {key}\n", encoding="utf-8")
        (path / ".gitignore").write_text(".local/\nnode_modules/\n.cache/\n", encoding="utf-8")
        self.commit(path, ".gitignore", *record["entries"].values())
        return path, record

    def register(self, path, record):
        source = self.base / (record["project_id"] + ".record.json")
        self.projects.atomic_json(source, record)
        return self.cli("register", "--parent", self.parent, "--record", source, "--path", path, "--apply")

    def init_args(self, pid="new-project"):
        return self.projects.parser().parse_args(["init", "--parent", str(self.parent), "--id", pid,
                                            "--name", "新项目", "--owner", "member-a", "--apply"])

    def prepare_full_release(self):
        tools = SCRIPT.parent
        for name in ("methods.py", "project_hook.py"):
            shutil.copyfile(tools / name, self.script.with_name(name))
        version = (tools.parent / "VERSION").read_text(encoding="utf-8").strip()
        (self.package / "VERSION").write_text(version + "\n", encoding="utf-8")
        release = self.base / "release"
        subprocess.run([sys.executable, "-B", str(tools / "methods.py"), "build",
                        "--root", str(tools.parent), "--output", str(release)],
                       check=True, capture_output=True)
        return version, release

    def external_path(self, name):
        workspace = tempfile.TemporaryDirectory(prefix="team-projects-external-")
        self.addCleanup(workspace.cleanup)
        return Path(workspace.name).resolve() / name

    def test_external_init_applies_locked_method_and_ordinary_unborn_commit(self):
        version, release = self.prepare_full_release()
        child = self.external_path("external")
        parent_remote, child_remote = self.base / "parent.git", self.base / "child.git"
        self.git(self.base, "clone", "--bare", str(self.parent), str(parent_remote))
        self.git(self.base, "init", "--bare", "--initial-branch=main", str(child_remote))
        args = ["init", "--parent", self.parent, "--id", "external", "--name", "新项目",
                "--owner", "member-a", "--path", child, "--package", release, "--baseline-backbone",
                "--remote", child_remote.as_uri()]
        preview = self.cli(*args)
        wrong_pin = self.cli(*args, "--expect-package-sha256", "0" * 64, "--apply", ok=False)
        self.assertEqual(wrong_pin["error"]["code"], "PACKAGE_CHANGED")
        self.assertFalse(child.exists())
        invocation = self.projects.parser().parse_args([*map(str, args), "--expect-package-sha256",
                                                        preview["package"]["sha256"], "--apply"])
        with mock.patch.object(self.projects, "ensure_initial_backbone_review",
                               side_effect=OSError("injected initial base failure")):
            with self.assertRaises(self.projects.ProjectError) as caught:
                self.projects.cmd_init(invocation)
        self.assertEqual(caught.exception.details["stage"], "initial_backbone_review")
        self.assertEqual(self.projects.load_registry(self.parent)["projects"], [])
        result = self.cli("recover", "--parent", self.parent, "--transaction",
                          caught.exception.details["transaction_id"], "--apply")
        self.assertIsNone(result["observation"]["head"])
        self.assertEqual(result["methods"], {"status": "adopted", "version": version})
        self.assertEqual(result["git_hook"]["status"], "installed")
        self.assertEqual(result["backbone_baseline"], "recorded")
        self.assertNotIn(str(child), (self.parent / "PROJECTS.json").read_text(encoding="utf-8"))
        paths = [item.decode("utf-8") for item in self.git(
            child, "ls-files", "-z", "--others", "--exclude-standard").stdout.split(b"\0") if item]
        profile = "ai-workplace/project-check.json"
        tool = child / ".team-governance/versions" / version / "tools/project_check.py"

        def check(command, *args):
            proc = subprocess.run([sys.executable, "-I", "-B", str(tool), command,
                                   "--repo", str(child), "--profile", profile, *args], capture_output=True)
            output = json.loads(proc.stdout)
            self.assertEqual(proc.returncode, 0, output)
            return output

        report = check("enter", "--paths", *paths, "--available-method-package", str(release))
        self.assertEqual(report["collaboration"]["methods"]["available_release"]["status"], "same_version")
        self.assertEqual(report["collaboration"]["git_hook"]["status"], "installed")
        self.assertEqual(report["collaboration"]["git_monitor"]["status"], "not_configured")
        self.git(child, "add", "--", *paths)
        rejected = self.git(child, "commit", "-m", "without index receipt", check=False)
        self.assertNotEqual(rejected.returncode, 0)
        check("save", "--paths", *paths, "--include-existing", *paths, "--delivery", "index")
        self.git(child, "commit", "-m", "first ordinary commit")
        head = self.git(child, "rev-parse", "HEAD").stdout.decode("ascii").strip()
        check("save", "--paths", *paths, "--include-existing", *paths, "--delivery", "commit", "--commit", head)
        self.git(child, "push", "origin", "main")
        self.commit(self.parent, "PROJECTS.json")
        self.git(self.parent, "push", parent_remote.as_uri(), "main")
        verified = self.cli("verify-shared", "--parent", self.parent, "--id", "external",
                            "--parent-remote", parent_remote.as_uri(), "--parent-ref", "refs/heads/main")
        self.assertEqual(verified["child"]["commit"], head)
        for name, expected in self.projects.OPTIONAL_ENTRIES.items():
            self.assertEqual(verified["child"]["entries"][name]["path"], expected)

    def test_external_recovery_reuses_adoption_and_preserves_post_scaffold_edits(self):
        _, release = self.prepare_full_release()
        child = self.external_path("external")
        args = self.init_args("external")
        args.path, args.package = str(child), str(release)
        with mock.patch.object(self.projects, "ensure_git_hook", side_effect=OSError("injected hook failure")):
            with self.assertRaises(self.projects.ProjectError) as caught:
                self.projects.cmd_init(args)
        failure = caught.exception.details
        self.assertEqual(failure["stage"], "install_git_hook")
        self.assertTrue(failure["registration_complete"])
        adoption = child / ".team-governance/adoption.json"
        before = adoption.read_bytes()
        readme = child / "README.md"
        readme.write_bytes(readme.read_bytes() + b"\nLater project text.\n")
        self.cli("init", "--parent", self.parent, "--id", "another", "--name", "另一个项目", "--owner", "member-a", "--apply")
        reply = self.cli("recover", "--parent", self.parent, "--transaction", failure["transaction_id"], "--apply")
        self.assertEqual(reply["git_hook"]["status"], "installed")
        self.assertEqual(adoption.read_bytes(), before)
        self.assertIn(b"Later project text.", readme.read_bytes())
        self.assertEqual([r["project_id"] for r in self.projects.load_registry(self.parent)["projects"]], ["external", "another"])

    def test_external_obtain_preserves_reference_behavior_and_rejects_nested_target(self):
        source, record = self.child("source")
        remote = self.base / "origin.git"
        self.git(self.base, "clone", "--bare", str(source), str(remote))
        record["remote_url"] = remote.as_uri()
        self.write_registry([record])
        nested = self.cli("obtain", "--parent", self.parent, "--id", "source", "--path", source / "nested", "--apply", ok=False)
        self.assertEqual(nested["error"]["code"], "TARGET_NESTED_REPOSITORY")
        target = self.external_path("reference")
        result = self.cli("obtain", "--parent", self.parent, "--id", "source", "--path", target, "--apply")
        self.assertEqual(result["checkout"], str(target))
        self.assertFalse((target / ".team-governance").exists())
        self.assertFalse((target / ".git/hooks/pre-commit").exists())
        self.assertEqual((target / "README.md").read_bytes(), (source / "README.md").read_bytes())

    def test_shared_readback_handles_empty_work_and_independent_parent_and_child_publication(self):
        parent_remote = self.base / "parent.git"
        self.git(self.base, "clone", "--bare", str(self.parent), str(parent_remote))
        for first in ("child", "parent"):
            pid = first + "-first"
            child = self.external_path(pid)
            child_remote = self.base / (pid + ".git")
            self.git(self.base, "init", "--bare", "--initial-branch=main", str(child_remote))
            self.cli("init", "--parent", self.parent, "--id", pid, "--name", "新项目", "--owner", "member-a",
                     "--path", child, "--remote", child_remote.as_uri(), "--apply")
            self.commit(child, *[item.decode() for item in self.git(child, "ls-files", "-z", "--others", "--exclude-standard").stdout.split(b"\0") if item])
            self.commit(self.parent, "PROJECTS.json")
            repositories = {"parent": (self.parent, parent_remote), "child": (child, child_remote)}
            args = ["verify-shared", "--parent", self.parent, "--id", pid, "--parent-remote", parent_remote.as_uri(),
                    "--parent-ref", "refs/heads/main"]

            def publish(side):
                checkout, remote = repositories[side]
                self.git(checkout, "push", remote.as_uri(), "refs/heads/main:refs/heads/main")

            publish(first)
            second = "parent" if first == "child" else "child"
            partial = self.cli(*args, ok=False)
            self.assertEqual(partial[first]["status"], "verified")
            self.assertEqual(partial[second]["status"], "not_shared")
            publish(second)
            complete = self.cli(*args)
            self.assertTrue(complete["shared_verified"])
            self.assertIn("work", complete["child"]["entries"])
            self.assertIn("structure", complete["child"]["entries"])
            self.assertNotIn("backbone_review", complete["child"]["entries"])
        self.assertEqual(self.cli(*args[:5], "--parent-remote", (self.base / "missing.git").as_uri(),
                                  "--parent-ref", "refs/heads/main", ok=False)["parent"]["status"], "unknown")

    def test_concurrent_parent_publication_preserves_other_registration(self):
        remote = self.base / "parent.git"
        self.git(self.base, "clone", "--bare", str(self.parent), str(remote))
        peer = self.base / "peer"
        self.git(self.base, "clone", str(remote), str(peer))
        peer_record = self.record("peer-project", "https://gitee.com/member/peer-project.git")
        original = json.loads((peer / "PROJECTS.json").read_bytes())
        original["projects"].append(peer_record)
        self.projects.atomic_json(peer / "PROJECTS.json", original)
        self.commit(peer, "PROJECTS.json")
        self.git(peer, "push", "origin", "main")

        pid = "new-project"
        candidate = self.record(pid, "git@gitee.com:member/other-project.git")
        self.write_registry([candidate])
        self.commit(self.parent, "PROJECTS.json")
        rejected = self.git(self.parent, "push", remote.as_uri(), "main", check=False)
        self.assertNotEqual(rejected.returncode, 0)
        args = ["verify-shared", "--parent", self.parent, "--id", pid, "--parent-remote", remote.as_uri(),
                "--parent-ref", "refs/heads/main"]
        self.assertEqual(self.cli(*args, ok=False)["parent"]["reason"], "project_not_in_remote_registry")
        self.git(self.parent, "fetch", remote.as_uri(), "refs/heads/main")
        merge = self.git(self.parent, "merge", "--no-commit", "FETCH_HEAD", check=False)
        self.assertNotEqual(merge.returncode, 0)  # Both sides edited the single registry.
        latest = json.loads(self.git(self.parent, "show", "FETCH_HEAD:PROJECTS.json").stdout)
        latest["projects"].append(candidate)
        self.projects.atomic_json(self.parent / "PROJECTS.json", latest)
        self.commit(self.parent, "PROJECTS.json")
        self.git(self.parent, "push", remote.as_uri(), "main")
        self.assertEqual(self.cli(*args, ok=False)["parent"]["status"], "verified")
        shared = json.loads(self.git(remote, "show", "refs/heads/main:PROJECTS.json").stdout)
        self.assertEqual(shared["projects"], [peer_record, candidate])

    def test_offline_registration_later_shares_same_authority_and_preserves_work_history(self):
        pid = "offline-project"
        child = self.external_path(pid)
        parent_remote, child_remote = self.base / "parent.git", self.base / "child.git"
        self.git(self.base, "clone", "--bare", str(self.parent), str(parent_remote))
        self.git(self.base, "init", "--bare", "--initial-branch=main", str(child_remote))
        self.cli("init", "--parent", self.parent, "--id", pid, "--name", "Offline", "--owner", "member-a",
                 "--path", child, "--apply")
        args = ["verify-shared", "--parent", self.parent, "--id", pid, "--parent-remote", parent_remote.as_uri(),
                "--parent-ref", "refs/heads/main"]
        self.assertEqual("remote_not_configured", self.cli(*args, ok=False)["child"]["reason"])

        ledger_path = child / "ai-workplace/work.json"
        operation = self.base / "operation.json"
        self.projects.atomic_json(operation, {
            "operation_id": "create-W-1", "action": "create", "work_id": "W-1",
            "authorization_ref": "fixture-offline-create", "expected_revision": 0,
            "actor": {"member_id": "member-a", "kind": "human", "tool": "fixture", "run_id": "offline"},
            "payload": {"title": "Existing work", "owner": "member-a", "requirement": "Preserve this history"},
        })
        subprocess.run([sys.executable, str(WORK_TOOL), "apply", "--file", str(ledger_path),
                        "--operation", str(operation), "--apply"], check=True, capture_output=True)
        original = json.loads(ledger_path.read_bytes())
        paths = self.git(child, "ls-files", "-z", "--others", "--exclude-standard").stdout.split(b"\0")
        self.commit(child, *[item.decode() for item in paths if item])

        ref = "refs/heads/main"
        self.git(child, "remote", "add", "origin", child_remote.as_uri())
        record = self.projects.find_record(self.parent, pid)
        record["remote_url"] = child_remote.as_uri()
        record["authority"]["remote"] = "origin"
        self.write_registry([record])
        self.commit(self.parent, "PROJECTS.json")
        self.git(self.parent, "push", parent_remote.as_uri(), "main")
        self.git(child, "push", "origin", "main")
        partial = self.cli(*args, ok=False)
        self.assertEqual("verified", partial["parent"]["status"])
        self.assertEqual("WORK_AUTHORITY_CONFLICT", partial["child"]["findings"][0]["code"])
        missing_parent = self.cli(*args[:5], "--parent-ref", ref, ok=False)
        self.assertEqual("remote_not_configured", missing_parent["parent"]["reason"])
        self.assertEqual("conflict", missing_parent["child"]["status"])

        self.projects.atomic_json(ledger_path, {})
        self.commit(child, "ai-workplace/work.json")
        self.git(child, "push", "origin", "main")
        self.assertEqual("WORK_SCHEMA_CONFLICT", self.cli(*args, ok=False)["child"]["findings"][0]["code"])

        new_work = {**original, "authority": {**original["authority"], "remote": child_remote.as_uri(), "ref": ref}}
        self.projects.atomic_json(ledger_path, new_work)
        self.commit(child, "ai-workplace/work.json")
        self.git(child, "push", "origin", "main")
        self.assertTrue(self.cli(*args)["shared_verified"])
        restored = json.loads(self.git(child_remote, "show", ref + ":ai-workplace/work.json").stdout)
        self.assertEqual({k: v for k, v in original.items() if k != "authority"},
                         {k: v for k, v in restored.items() if k != "authority"})
        replay = subprocess.run([sys.executable, str(WORK_TOOL), "verify-shared", "--file", str(ledger_path),
                                 "--repo", str(child), "--operation-id", "create-W-1"],
                                check=True, capture_output=True)
        self.assertEqual("shared_verified", json.loads(replay.stdout)["status"])

        peer = self.base / "peer"
        self.git(self.base, "clone", str(parent_remote), str(peer))
        reg = json.loads((peer / "PROJECTS.json").read_bytes())
        reg["projects"][0]["authority"]["branch"] = "refs/heads/other"
        self.projects.atomic_json(peer / "PROJECTS.json", reg)
        self.commit(peer, "PROJECTS.json")
        self.git(peer, "push", "origin", "main")
        conflict = self.cli(*args, ok=False)
        self.assertEqual("remote_registration_differs", conflict["parent"]["reason"])
        self.assertEqual("verified", conflict["child"]["status"])

    def test_preview_changes_nothing(self):
        before = (self.parent / "PROJECTS.json").read_bytes()
        result = self.cli("init", "--parent", self.parent, "--id", "new-project", "--name", "项目", "--owner", "member-a")
        self.assertEqual(result["status"], "preview")
        self.assertFalse((self.parent / "projects/new-project").exists())
        self.assertFalse((self.parent / ".local").exists())
        self.assertEqual(before, (self.parent / "PROJECTS.json").read_bytes())

    def test_init_links_independent_repo_registry_mapping_and_real_work_tool(self):
        result = self.cli("init", "--parent", self.parent, "--id", "new-project", "--name", "中文🌱", "--owner", "member-a", "--apply")
        child = self.parent / "projects/new-project"
        self.assertEqual(Path(self.git(child, "rev-parse", "--show-toplevel").stdout.decode().strip()), child)
        self.assertTrue(result["registration_complete"])
        self.assertFalse(result["shared_verified"])
        state = self.projects.read_json(child / "ai-workplace/work.json")
        self.assertEqual(state["schema"], "team-work/v1")
        self.assertEqual(state["project_id"], "new-project")
        self.assertEqual(self.projects.load_mapping(self.parent)["paths"]["new-project"], str(child))
        self.assertEqual(len(self.projects.load_registry(self.parent)["projects"]), 1)
        status = self.git(self.parent, "status", "--short").stdout.decode()
        self.assertNotIn("projects/", status)
        self.assertNotIn(".local/", status)
        self.assertFalse(self.git(child, "rev-parse", "--verify", "HEAD", check=False).returncode == 0)
        self.commit(child, "README.md", "AGENTS.md", ".gitignore", "ai-workplace")
        snap = self.cli("snapshot", "--parent", self.parent, "--id", "new-project")
        self.assertEqual(set(snap["projects"][0]["entries"]), {*self.projects.ENTRIES, "structure"})

    def test_unborn_snapshot_does_not_fall_back_to_working_tree(self):
        self.projects.cmd_init(self.init_args())
        result = self.cli("snapshot", "--parent", self.parent, ok=False)
        self.assertEqual(result["projects"][0]["error"]["code"], "REF_UNAVAILABLE")

    def test_missing_work_tool_fails_before_creating_project(self):
        (self.parent / "tools").mkdir()
        shutil.copyfile(WORK_TOOL, self.parent / "tools/work.py")
        (self.package / "tools/work.py").unlink()
        result = self.cli("init", "--parent", self.parent, "--id", "new-project", "--name", "Name", "--owner", "member-a", "--apply", ok=False)
        self.assertEqual(result["error"]["code"], "MISSING_WORK_TOOL")
        self.assertFalse((self.parent / "projects/new-project").exists())

    def test_installed_package_uses_its_own_work_tool_and_version(self):
        (self.parent / "tools").mkdir()
        (self.parent / "tools/work.py").write_text("raise SystemExit('wrong maintenance version invoked')\n", encoding="utf-8")
        (self.parent / "VERSION").write_text("9.9.9\n", encoding="utf-8")
        result = self.cli("init", "--parent", self.parent, "--id", "new-project", "--name", "Name", "--owner", "member-a", "--apply")
        self.assertTrue(result["registration_complete"])
        self.assertEqual(self.projects.find_record(self.parent, "new-project")["adoption"]["version"], "0.1.0")
        state = self.projects.read_json(self.parent / "projects/new-project/ai-workplace/work.json")
        self.assertEqual(state["schema"], "team-work/v1")

    def test_atomic_file_io_exceeds_windows_legacy_path_limit(self):
        folder = self.base
        while len(str(folder / "long-record.json")) <= 260:
            folder = folder / ("long-component-" * 4)
        target = folder / "long-record.json"
        self.assertGreater(len(str(target)), 260)
        self.projects.atomic_json(target, {"value": "long path"})
        self.assertEqual(self.projects.read_json(target), {"value": "long path"})

    def test_existing_target_is_never_initialized_or_overwritten(self):
        target = self.parent / "projects/new-project"
        target.mkdir(parents=True)
        (target / "keep.txt").write_text("user", encoding="utf-8")
        with self.assertRaises(self.projects.ProjectError) as caught:
            self.projects.cmd_init(self.init_args())
        self.assertEqual(caught.exception.code, "TARGET_EXISTS")
        self.assertEqual((target / "keep.txt").read_text(), "user")
        self.assertFalse((target / ".git").exists())

    def test_mapping_write_failure_is_reported_and_resumable(self):
        original = self.projects.atomic_json

        def fail_mapping(path, value):
            if path == self.parent / ".local/checkouts.json":
                raise OSError("synthetic mapping write failure")
            return original(path, value)

        with mock.patch.object(self.projects, "atomic_json", side_effect=fail_mapping):
            with self.assertRaises(self.projects.ProjectError) as caught:
                self.projects.cmd_init(self.init_args())
        self.assertEqual(caught.exception.code, "TRANSACTION_INCOMPLETE")
        self.assertIn("reason", caught.exception.details["cause_details"])
        self.assertEqual(caught.exception.details["stage"], "register_and_map")
        tx = caught.exception.details["transaction_id"]
        self.assertEqual(len(self.projects.load_registry(self.parent)["projects"]), 1)
        self.assertFalse((self.parent / ".local/checkouts.json").exists())
        journal = self.projects.read_json(self.projects.journal_path(self.parent, tx))
        self.assertEqual(journal["status"], "needs_attention")
        result = self.cli("recover", "--parent", self.parent, "--transaction", tx, "--apply")
        self.assertTrue(result["registration_complete"])
        self.assertEqual(len(self.projects.load_registry(self.parent)["projects"]), 1)
        self.assertIn("new-project", self.projects.load_mapping(self.parent)["paths"])

    def test_work_init_failure_remains_pending_then_recovers(self):
        original = (self.package / "tools/work.py").read_bytes()
        (self.package / "tools/work.py").write_text("raise SystemExit(4)\n", encoding="utf-8")
        with self.assertRaises(self.projects.ProjectError) as caught:
            self.projects.cmd_init(self.init_args())
        self.assertEqual(caught.exception.details["cause"], "WORK_INIT_FAILED")
        self.assertEqual(self.projects.load_registry(self.parent)["projects"], [])
        (self.package / "tools/work.py").write_bytes(original)
        self.cli("recover", "--parent", self.parent, "--transaction", caught.exception.details["transaction_id"], "--apply")

    def test_registry_write_failure_leaves_explicit_pending_project_and_preserves_later_registration(self):
        original = self.projects.atomic_json

        def fail_registry(path, value):
            if path == self.parent / "PROJECTS.json":
                raise OSError("synthetic registry failure")
            return original(path, value)

        with mock.patch.object(self.projects, "atomic_json", side_effect=fail_registry):
            with self.assertRaises(self.projects.ProjectError) as caught:
                self.projects.cmd_init(self.init_args())
        self.assertTrue((self.parent / "projects/new-project/.git").is_dir())
        self.assertEqual(self.projects.load_registry(self.parent)["projects"], [])
        other, record = self.child("other-project")
        self.register(other, record)
        self.cli("recover", "--parent", self.parent, "--transaction", caught.exception.details["transaction_id"], "--apply")
        self.assertEqual({r["project_id"] for r in self.projects.load_registry(self.parent)["projects"]}, {"other-project", "new-project"})

    def test_recovery_refuses_target_without_transaction_provenance(self):
        with mock.patch.object(self.projects, "ensure_scaffold", side_effect=OSError("synthetic stop before target creation")):
            with self.assertRaises(self.projects.ProjectError) as caught:
                self.projects.cmd_init(self.init_args())
        target = self.parent / "projects/new-project"
        target.mkdir(parents=True)
        (target / "keep.txt").write_text("another writer", encoding="utf-8")
        result = self.cli("recover", "--parent", self.parent, "--transaction", caught.exception.details["transaction_id"], "--apply", ok=False)
        self.assertEqual(result["error"]["cause"], "TARGET_NOT_OWNED")
        self.assertEqual((target / "keep.txt").read_text(), "another writer")
        self.assertFalse((target / ".git").exists())

    def test_recovery_preserves_user_edits_and_reports_conflict(self):
        with mock.patch.object(self.projects, "initialize_work", side_effect=self.projects.ProjectError("FIXTURE", "fail once")):
            with self.assertRaises(self.projects.ProjectError) as caught:
                self.projects.cmd_init(self.init_args())
        readme = self.parent / "projects/new-project/README.md"
        readme.write_text("user edited entry", encoding="utf-8")
        result = self.cli("recover", "--parent", self.parent, "--transaction", caught.exception.details["transaction_id"], "--apply", ok=False)
        self.assertEqual(result["error"]["cause"], "SCAFFOLD_CONFLICT")
        self.assertEqual(readme.read_text(), "user edited entry")

    def test_completed_recovery_is_readonly_after_project_has_changed(self):
        result = self.projects.cmd_init(self.init_args())
        readme = self.parent / "projects/new-project/README.md"
        readme.write_text("later user work", encoding="utf-8")
        reply = self.cli("recover", "--parent", self.parent, "--transaction", result["transaction_id"], "--apply")
        self.assertEqual(reply["status"], "already_complete")
        self.assertEqual(readme.read_text(), "later user work")

    def test_known_nested_worktrees_preserved_and_unknown_nested_repo_rejected(self):
        child, _ = self.child("legacy-project", legacy=True)
        original = (child / "README.md").read_bytes()
        for name in ("review-a", "review-b"):
            self.git(child, "worktree", "add", "--detach", str(child / ".local" / name), "HEAD")
        (child / "unknown.txt").write_text("do not alter", encoding="utf-8")
        result = self.projects.inspect_repository(child)
        self.assertEqual(result["legal_nested_worktrees"], [".local/review-a", ".local/review-b"])
        self.assertEqual((child / "README.md").read_bytes(), original)
        self.assertEqual((child / "unknown.txt").read_text(), "do not alter")
        nested = child / "node_modules/hidden-project"
        nested.mkdir(parents=True)
        self.git(nested, "init", "--initial-branch=main", "--template=")
        with self.assertRaises(self.projects.ProjectError) as caught:
            self.projects.inspect_repository(child)
        self.assertEqual(caught.exception.code, "UNKNOWN_NESTED_REPOSITORY")

    def test_scan_limit_never_reports_success(self):
        child, _ = self.child("legacy-project")
        result = self.cli("inspect", "--path", child, "--max-entries", "1", ok=False)
        self.assertEqual(result["error"]["code"], "SCAN_LIMIT")

    def test_legacy_registration_changes_only_parent(self):
        child, record = self.child("legacy-project", legacy=True)
        (child / "unknown.zip").write_bytes(b"synthetic opaque attachment")
        status = self.git(child, "status", "--porcelain=v1", "-z").stdout
        before = {p: (child / p).read_bytes() for p in record["entries"].values()}
        self.register(child, record)
        self.assertEqual(status, self.git(child, "status", "--porcelain=v1", "-z").stdout)
        self.assertEqual(before, {p: (child / p).read_bytes() for p in record["entries"].values()})
        self.assertFalse((child / "ai-workplace").exists())
        result = self.cli("snapshot", "--parent", self.parent, "--id", "legacy-project", "--include-content")
        committed = self.git(child, "show", "HEAD:" + record["entries"]["current"]).stdout.decode("utf-8")
        self.assertEqual(result["projects"][0]["entries"]["current"]["content"], committed)

    def test_legacy_uppercase_id_and_missing_work_preserve_source(self):
        pid = "TASE-006-agent-architecture"
        child, record = self.child(pid, legacy=True)
        old_work = record["entries"].pop("work")
        (child / old_work).unlink()
        self.commit(child, old_work)
        before = {entry: (child / entry).read_bytes() for entry in record["entries"].values()}
        head = self.git(child, "rev-parse", "HEAD").stdout
        status = self.git(child, "status", "--porcelain=v1", "-z").stdout
        result = self.register(child, record)
        self.assertTrue(result["registration_complete"])
        self.assertEqual(result["project_id"], pid)
        self.assertEqual(self.projects.find_record(self.parent, pid), record)
        self.assertEqual(self.projects.load_mapping(self.parent)["paths"][pid], str(child))
        self.assertEqual(head, self.git(child, "rev-parse", "HEAD").stdout)
        self.assertEqual(status, self.git(child, "status", "--porcelain=v1", "-z").stdout)
        self.assertEqual(before, {entry: (child / entry).read_bytes() for entry in record["entries"].values()})
        self.assertFalse((child / "ai-workplace").exists())
        snapshot = self.cli("snapshot", "--parent", self.parent, "--id", pid, "--include-content")
        observed = snapshot["projects"][0]
        self.assertEqual(snapshot["status"], "observed_with_unknowns")
        self.assertEqual(observed["entries"]["work"], {"path": None, "status": "not_registered"})
        self.assertEqual(observed["unknowns"][0]["code"], "WORK_ENTRY_NOT_REGISTERED")
        self.assertEqual(observed["commit"], head.decode().strip())
        self.assertEqual(observed["findings"], [])
        self.assertEqual(observed["entries"]["current"]["content"], before[record["entries"]["current"]].decode())

    def test_new_id_stays_lowercase_and_lookup_does_not_create_case_alias(self):
        result = self.cli("init", "--parent", self.parent, "--id", "New-project", "--name", "Name", "--owner", "member-a", "--apply", ok=False)
        self.assertEqual(result["error"]["code"], "PROJECT_ID")
        self.assertFalse((self.parent / "projects/New-project").exists())
        child, record = self.child("TASE-006-agent-architecture", legacy=True)
        self.register(child, record)
        for command in ("snapshot", "obtain"):
            result = self.cli(command, "--parent", self.parent, "--id", "tase-006-agent-architecture", ok=False)
            self.assertEqual(result["error"]["code"], "PROJECT_ID_CASE")
            self.assertEqual(result["error"]["project_id"], record["project_id"])
        self.assertEqual(len(self.projects.load_registry(self.parent)["projects"]), 1)

    def test_case_only_duplicate_registry_and_registration_are_rejected(self):
        original = self.record("Legacy-project", legacy=True)
        alias = self.record("legacy-project", legacy=True)
        self.write_registry([original, alias])
        with self.assertRaises(self.projects.ProjectError) as caught:
            self.projects.load_registry(self.parent)
        self.assertEqual(caught.exception.code, "DUPLICATE_PROJECT")
        self.write_registry([original])
        before = (self.parent / "PROJECTS.json").read_bytes()
        with self.assertRaises(self.projects.ProjectError) as caught:
            self.projects.merge_registration(self.parent, alias, self.base / "different-repo")
        self.assertEqual(caught.exception.code, "DUPLICATE_PROJECT")
        self.assertEqual((self.parent / "PROJECTS.json").read_bytes(), before)
        self.assertFalse((self.parent / ".local/checkouts.json").exists())

    def test_case_only_mapping_collision_or_mismatch_cannot_fall_back(self):
        mapping_path = self.parent / ".local/checkouts.json"
        for paths, expected in (({"Legacy-project": str(self.base / "one"), "legacy-project": str(self.base / "two")}, "DUPLICATE_MAPPING"),
                                ({"Legacy-project": str(self.base / "one")}, "PROJECT_ID_CASE")):
            with self.subTest(expected=expected):
                self.write_registry([] if expected == "DUPLICATE_MAPPING" else [self.record("legacy-project", legacy=True)])
                self.projects.atomic_json(mapping_path, {"schema": "checkout-map/v1", "paths": paths})
                with self.assertRaises(self.projects.ProjectError) as caught:
                    self.projects.load_mapping(self.parent)
                self.assertEqual(caught.exception.code, expected)
        # An orphan mapping also prevents a second spelling from being registered.
        self.write_registry([])
        with self.assertRaises(self.projects.ProjectError) as caught:
            self.projects.merge_registration(self.parent, self.record("legacy-project", legacy=True), self.base / "new")
        self.assertEqual(caught.exception.code, "PROJECT_ID_CASE")

    def test_readme_uppercase_or_malformed_identity_is_not_silently_ignored(self):
        child, record = self.child("TASE-006-agent-architecture", legacy=True)
        wrong = self.record("tase-006-agent-architecture", legacy=True)
        for identity in ("TASE-006-agent-architecture", "", "invalid_id"):
            with self.subTest(identity=identity):
                (child / "README.md").write_text("project_id: " + identity + "\n", encoding="utf-8")
                with self.assertRaises(self.projects.ProjectError) as caught:
                    self.projects.validate_identity(child, wrong)
                self.assertEqual(caught.exception.code, "PROJECT_ID_CONFLICT")
        self.assertEqual(self.projects.load_registry(self.parent)["projects"], [])

    def test_only_legacy_may_omit_work_and_never_accepts_null_or_extra_entries(self):
        for mode in ("legacy", "git", "thoth"):
            record = self.record("existing-project", legacy=mode == "legacy")
            record["authority"]["mode"] = mode
            record["entries"].pop("work")
            if mode == "legacy":
                self.assertEqual(self.projects.validate_record(record), record)
            else:
                with self.assertRaises(self.projects.ProjectError) as caught:
                    self.projects.validate_record(record)
                self.assertEqual(caught.exception.code, "ENTRIES")
        for entry in (None, "", "../external.md"):
            record = self.record("existing-project", legacy=True)
            record["entries"]["work"] = entry
            with self.assertRaises(self.projects.ProjectError) as caught:
                self.projects.validate_record(record)
            self.assertEqual(caught.exception.code, "INVALID_PATH")
        record = self.record("existing-project", legacy=True)
        record["entries"]["invented"] = "README.md"
        with self.assertRaises(self.projects.ProjectError) as caught:
            self.projects.validate_record(record)
        self.assertEqual(caught.exception.code, "ENTRIES")

        optional = self.record("planned")
        optional["entries"].update(self.projects.OPTIONAL_ENTRIES)
        self.assertEqual(self.projects.validate_record(optional), optional)
        del optional["entries"]["structure"]
        with self.assertRaises(self.projects.ProjectError):
            self.projects.validate_record(optional)

    def test_scaffold_profile_matches_package_and_preserves_version_bytes(self):
        (self.parent / "VERSION").write_text("9.9.9\n", encoding="utf-8")
        self.projects.cmd_init(self.init_args())
        child = self.parent / "projects/new-project"
        profile = self.projects.read_json(child / "ai-workplace/project-check.json")
        self.assertEqual(profile["project_id"], "new-project")
        self.assertEqual(profile["entries"], self.projects.ENTRIES)
        self.assertEqual(profile["methods"]["expected_version"], "0.1.0")
        self.assertEqual(profile["methods"]["adoption"], ".team-governance/adoption.json")
        # The profile is executable by the real checker contract, not a second schema.
        checker_path = SCRIPT.with_name("project_check.py")
        spec = importlib.util.spec_from_file_location("real_project_check", checker_path)
        checker = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(checker)
        self.assertEqual(checker.load_profile(child, "ai-workplace/project-check.json"), profile)
        package_file = ".team-governance/versions/0.1.0/sample.txt"
        result = self.git(child, "check-attr", "text", "--", package_file).stdout.decode()
        self.assertIn(": text: unset", result)
        self.assertFalse((child / ".git/hooks/pre-commit").exists())
        self.assertIn("首次在本机进入", (child / "AGENTS.md").read_text(encoding="utf-8"))

    def test_initializes_exploration_with_only_explicit_project_goal(self):
        args = self.init_args()
        args.goal = "Clarify who uses the report"
        self.projects.cmd_init(args)
        child = self.parent / "projects/new-project"
        profile = self.projects.read_json(child / "ai-workplace/project-check.json")
        review = profile["backbone_review"]
        structure = self.projects.read_json(child / review["structure"])
        self.assertEqual(structure["currentFocus"], args.goal)
        self.assertEqual(structure["backbone"], {"mode": "exploring", "itemIds": []})
        self.assertFalse((child / review["record"]).exists())
        self.assertNotIn("currentFocus", json.loads(self.projects.scaffold({
            "project_id": "another-project", "display_name": "Another project",
            "entries": self.projects.ENTRIES, "adoption": {"version": "0.5.0"},
        })[review["structure"]]))

    def test_registration_keeps_other_records_and_rejects_id_mismatch(self):
        a, ra = self.child("project-a")
        b, rb = self.child("project-b")
        self.register(a, ra)
        self.register(b, rb)
        self.assertEqual(len(self.projects.load_registry(self.parent)["projects"]), 2)
        wrong = self.record("wrong-id")
        record_path = self.base / "wrong.json"
        self.projects.atomic_json(record_path, wrong)
        result = self.cli("register", "--parent", self.parent, "--record", record_path, "--path", a, "--apply", ok=False)
        self.assertEqual(result["error"]["code"], "PROJECT_ID_CONFLICT")
        self.assertEqual(len(self.projects.load_registry(self.parent)["projects"]), 2)

    def test_snapshots_bind_each_repo_to_own_commit_and_ignore_dirty_files(self):
        a, ra = self.child("project-a")
        b, rb = self.child("project-b")
        self.register(a, ra)
        self.register(b, rb)
        a_sha = self.git(a, "rev-parse", "HEAD").stdout.decode().strip()
        b_sha = self.git(b, "rev-parse", "HEAD").stdout.decode().strip()
        (a / "README.md").write_text("uncommitted replacement", encoding="utf-8")
        result = self.cli("snapshot", "--parent", self.parent, "--include-content")
        self.assertEqual([p["commit"] for p in result["projects"]], [a_sha, b_sha])
        self.assertIn("original readme", result["projects"][0]["entries"]["readme"]["content"])
        self.assertFalse(result["network_used"])

    def test_ref_is_resolved_once_even_if_branch_advances_during_read(self):
        child, record = self.child("project-a")
        self.register(child, record)
        old = self.git(child, "rev-parse", "HEAD").stdout.decode().strip()
        resolver = self.projects.resolve_commit

        def advance(root, ref):
            result = resolver(root, ref)
            (child / "README.md").write_text("project_id: project-a\nnew committed body\n", encoding="utf-8")
            self.commit(child, "README.md")
            return result

        with mock.patch.object(self.projects, "resolve_commit", side_effect=advance):
            result = self.projects.snapshot_one(self.parent, record, True)
        self.assertEqual(result["commit"], old)
        self.assertIn("original readme", result["entries"]["readme"]["content"])

    def test_missing_entry_in_commit_cannot_be_satisfied_by_local_file(self):
        child, record = self.child("project-a")
        self.register(child, record)
        self.git(child, "rm", "--cached", "--", record["entries"]["rules"])
        self.git(child, "commit", "-m", "synthetic missing entry")
        self.assertTrue((child / record["entries"]["rules"]).exists())
        result = self.cli("snapshot", "--parent", self.parent, ok=False)
        self.assertEqual(result["projects"][0]["findings"][0]["code"], "ENTRY_MISSING")

    def test_symlink_blob_entry_is_rejected_without_following(self):
        child, record = self.child("project-a")
        self.register(child, record)
        blob = self.git(child, "hash-object", "-w", "--stdin", input=b"../../outside-secret").stdout.decode().strip()
        self.git(child, "update-index", "--add", "--cacheinfo", f"120000,{blob},AGENTS.md")
        self.git(child, "commit", "-m", "synthetic symlink")
        result = self.cli("snapshot", "--parent", self.parent, ok=False)
        self.assertEqual(result["projects"][0]["findings"][0]["code"], "ENTRY_NOT_REGULAR")

    def test_obtain_clones_only_selected_repo_at_nondefault_ref(self):
        source, record = self.child("project-a")
        self.git(source, "checkout", "-b", "feature/first")
        (source / "feature.txt").write_text("feature content", encoding="utf-8")
        expected = self.commit(source, "feature.txt")
        bare = self.base / "remote-a.git"
        self.git(self.base, "clone", "--bare", "--no-hardlinks", str(source), str(bare))
        self.git(bare, "symbolic-ref", "HEAD", "refs/heads/main")
        record.update(remote_url=bare.as_uri(), read_ref="refs/heads/feature/first")
        other = self.record("project-b", (self.base / "does-not-exist.git").as_uri())
        self.write_registry([record, other])
        preview = self.cli("obtain", "--parent", self.parent, "--id", "project-a")
        self.assertFalse(preview["network_used"])
        self.assertFalse((self.parent / "projects/project-a").exists())
        result = self.cli("obtain", "--parent", self.parent, "--id", "project-a", "--apply")
        checkout = self.parent / "projects/project-a"
        self.assertEqual(self.git(checkout, "rev-parse", "HEAD").stdout.decode().strip(), expected)
        self.assertTrue(result["registration_complete"])
        self.assertFalse((self.parent / "projects/project-b").exists())
        second = self.cli("obtain", "--parent", self.parent, "--id", "project-a", "--apply")
        self.assertEqual(second["status"], "already_mapped")
        self.assertFalse(second["network_used"])

    def test_obtain_does_not_replace_existing_unmapped_checkout(self):
        target = self.parent / "projects/project-a"
        target.mkdir(parents=True)
        (target / "keep.txt").write_text("user state", encoding="utf-8")
        self.write_registry([self.record("project-a", (self.base / "unreachable.git").as_uri())])
        result = self.cli("obtain", "--parent", self.parent, "--id", "project-a", "--apply", ok=False)
        self.assertEqual(result["error"]["code"], "TARGET_EXISTS")
        self.assertEqual((target / "keep.txt").read_text(), "user state")

    def test_obtain_mapping_failure_recovers_owned_clone_without_replacing_it(self):
        source, record = self.child("project-a")
        bare = self.base / "remote-a.git"
        self.git(self.base, "clone", "--bare", "--no-hardlinks", str(source), str(bare))
        record["remote_url"] = bare.as_uri()
        self.write_registry([record])
        original = self.projects.atomic_json

        def fail_mapping(path, value):
            if path == self.parent / ".local/checkouts.json":
                raise OSError("synthetic mapping failure")
            return original(path, value)

        args = self.projects.parser().parse_args(["obtain", "--parent", str(self.parent), "--id", "project-a", "--apply"])
        with mock.patch.object(self.projects, "atomic_json", side_effect=fail_mapping):
            with self.assertRaises(self.projects.ProjectError) as caught:
                self.projects.cmd_obtain(args)
        child = self.parent / "projects/project-a"
        (child / "later.txt").write_text("preserve after failed mapping", encoding="utf-8")
        result = self.cli("recover", "--parent", self.parent, "--transaction", caught.exception.details["transaction_id"], "--apply")
        self.assertTrue(result["registration_complete"])
        self.assertEqual((child / "later.txt").read_text(), "preserve after failed mapping")

    def test_parent_lock_is_not_stolen(self):
        local = self.parent / ".local"
        local.mkdir()
        (local / "projects.lock").write_text('{"token":"another-writer","pid":1}', encoding="utf-8")
        result = self.cli("init", "--parent", self.parent, "--id", "new-project", "--name", "Name", "--owner", "member-a", "--apply", ok=False)
        self.assertEqual(result["error"]["code"], "PARENT_LOCKED")
        self.assertIn("another-writer", (local / "projects.lock").read_text())
        self.assertFalse((self.parent / "projects/new-project").exists())

    def test_missing_ignore_boundary_refuses_creation(self):
        (self.parent / ".gitignore").write_text(".local/\n", encoding="utf-8")
        result = self.cli("init", "--parent", self.parent, "--id", "new-project", "--name", "Name", "--owner", "member-a", "--apply", ok=False)
        self.assertEqual(result["error"]["code"], "PARENT_IGNORE")
        self.assertFalse((self.parent / "projects/new-project").exists())

    def test_credential_remote_and_escaping_entries_are_rejected(self):
        for mutation, expected in (({"remote_url": "https://user:secret@example.invalid/repo.git"}, "REMOTE_CREDENTIALS"),
                                   ({"entries": {**self.projects.ENTRIES, "current": "../outside.md"}}, "INVALID_PATH"),
                                   ({"read_ref": "HEAD"}, "READ_REF")):
            record = self.record("project-a")
            record.update(mutation)
            with self.assertRaises(self.projects.ProjectError) as caught:
                self.projects.validate_record(record)
            self.assertEqual(caught.exception.code, expected)


if __name__ == "__main__":
    unittest.main()
