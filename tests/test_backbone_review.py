import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1] / "tools"
PROFILE = "project-check.json"
SIDECAR = "process/backbone-review.json"
STRUCTURE = "process/map-structure.json"
WORK = "process/work.json"


@unittest.skipUnless(shutil.which("node"), "Backbone review uses Node 20+")
class BackboneReviewIntegration(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.git("init")
        self.git("config", "user.name", "Backbone fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "core.autocrlf", "false")
        for name, value in {".gitignore": ".local/\n", "AGENTS.md": "# Rules\n",
                            "README.md": "# Project\n", "CURRENT.md": "project_id: fixture\n",
                            "application.py": "pass\n"}.items():
            (self.repo / name).write_text(value, encoding="utf-8")
        self.write(PROFILE, {
            "schema": "team-project-check-profile/v1", "project_id": "fixture",
            "entries": {"rules": "AGENTS.md", "readme": "README.md", "current": "CURRENT.md", "work": WORK},
            "backbone_review": {"structure": STRUCTURE, "record": SIDECAR},
        })
        self.structure = {"schema": "thoth-collaboration-structure/v1", "projectId": "fixture",
                          "currentFocus": "Initial goal", "backbone": {"mode": "exploring", "itemIds": []}, "relations": []}
        self.write(STRUCTURE, self.structure)
        self.run_tool("work", "init", "--file", str(self.repo / WORK),
                      "--project-id", "fixture", "--owner", "alice", "--apply")
        self.git("add", "--", ".gitignore", "AGENTS.md", "README.md", "CURRENT.md",
                 "application.py", PROFILE, STRUCTURE, WORK)
        self.git("commit", "-m", "Create project")

    def write(self, name, data):
        target = self.repo / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def git(self, *args):
        reply = subprocess.run(["git", "-C", str(self.repo), *args], capture_output=True)
        self.assertEqual(0, reply.returncode, reply.stderr.decode(errors="replace"))
        return reply.stdout.decode().strip()

    def run_tool(self, tool, *args, code=0, env=None):
        reply = subprocess.run([sys.executable, "-I", "-B", str(TOOLS / (tool + ".py")), *args],
                               capture_output=True, cwd=self.repo, env=env)
        self.assertEqual(code, reply.returncode, reply.stderr.decode(errors="replace") + reply.stdout.decode())
        return json.loads(reply.stdout)

    def check(self, *args, tool="backbone_review", code=0):
        mode = args[0]
        return self.run_tool(tool, mode, "--repo", str(self.repo), "--profile", PROFILE, *args[1:], code=code)

    def record(self, mode, expected, *args, code=0):
        return self.check(mode, "--expected", expected, "--reason", "Compare the registered work",
                          "--recorded-by", "alice/ai", "--responsible-human", "alice",
                          "--evidence", WORK, *args, code=code)

    def create(self, work_id="W-1"):
        revision = json.loads((self.repo / WORK).read_text(encoding="utf-8"))["revision"]
        self.write("op.json", {
            "operation_id": "create-" + work_id, "action": "create", "work_id": work_id,
            "authorization_ref": "fixture", "expected_revision": revision,
            "actor": {"member_id": "alice", "kind": "human", "tool": "testing", "run_id": "fixture"},
            "payload": {"title": "First task", "owner": "alice", "requirement": "Explore value"},
        })
        self.run_tool("work", "apply", "--file", str(self.repo / WORK), "--operation", "op.json", "--apply")

    def test_advisory_disposition_uses_the_original_sidecar_and_survives_shared_commit(self):
        ids = [f"W-{number}" for number in range(1, 7)]
        for work_id in ids:
            self.create(work_id)
        self.structure["backbone"] = {"mode": "defined", "itemIds": ids}
        self.write(STRUCTURE, self.structure)
        initial = self.check("check")
        self.record("baseline", initial["fingerprint"])
        old = json.loads((self.repo / SIDECAR).read_text(encoding="utf-8"))
        self.assertNotIn("reviewedAdvisoryIds", old)
        pending = self.check("check")
        self.assertEqual(pending["state"], "needs_review")
        finding = pending["findings"][0]
        self.assertEqual(finding["code"], "backbone_granularity")
        self.assertEqual(self.check("check")["findings"], pending["findings"])
        originals = {name: (self.repo / name).read_bytes() for name in (WORK, STRUCTURE)}
        self.record("record", pending["fingerprint"], "--resolution", "unchanged")
        saved = json.loads((self.repo / SIDECAR).read_text(encoding="utf-8"))
        self.assertEqual(saved["reviewedAdvisoryIds"], [finding["id"]])
        for name, data in originals.items():
            self.assertEqual((self.repo / name).read_bytes(), data)
        self.git("add", WORK, STRUCTURE, SIDECAR)
        self.git("commit", "-m", "Keep the explained six paths")
        version = self.git("rev-parse", "HEAD")
        self.assertEqual(self.check("check", "--commit", version)["state"], "current")
        self.create("W-7")
        self.structure["backbone"]["itemIds"].append("W-7")
        self.write(STRUCTURE, self.structure)
        changed = self.check("check")
        renewed = next(item for item in changed["findings"] if item["code"] == "backbone_granularity")
        self.assertNotEqual(renewed["id"], finding["id"])
        self.record("record", changed["fingerprint"], "--resolution", "deferred", "--follow-up", "Review the additional path together")
        self.assertEqual(self.check("check")["state"], "deferred")

    def test_workflow_leaves_missed_review_visible_across_commits_and_requires_staged_receipt(self):
        initial = self.check("check")
        self.assertEqual(initial["findings"][0]["code"], "baseline_required")
        self.assertFalse((self.repo / SIDECAR).exists())
        self.assertEqual(self.record("baseline", initial["fingerprint"])["resolution"], "baseline")
        self.git("add", SIDECAR)
        self.git("commit", "-m", "Adopt maintenance baseline")
        (self.repo / "application.py").write_text("print('routine')\n", encoding="utf-8")
        self.git("add", "application.py")
        self.git("commit", "-m", "Routine source change")
        self.assertEqual(self.check("check", "--index")["state"], "current")

        self.create()
        self.git("add", WORK)
        self.git("commit", "-m", "New unassigned work")
        version = self.git("rev-parse", "HEAD")
        finding = self.check("check", "--commit", version)
        self.assertEqual(finding["findings"][0]["itemIds"], ["W-1"])
        self.assertEqual(self.check("enter", "--paths", "application.py", tool="project_check")["backbone_review"]["state"], "needs_review")
        self.assertEqual(self.record("record", initial["fingerprint"], "--resolution", "unchanged", code=2)["code"],
                         "backbone_stale")

        (self.repo / "application.py").write_text("print('second routine change')\n", encoding="utf-8")
        self.git("add", "application.py")
        pending = self.check("check")["fingerprint"]
        self.record("record", pending, "--resolution", "unchanged")
        self.assertEqual(self.check("check", "--index")["state"], "needs_review")
        self.assertEqual(self.check("check")["state"], "current")
        repair = self.check("repair", tool="project_check")
        self.check("repair", "--apply", "--plan", repair["plan_id"], tool="project_check")
        failed = self.check("save", "--paths", "application.py", SIDECAR, tool="project_check", code=2)
        self.assertTrue(any(issue["code"] == "delivery_entry_stale" for issue in failed["issues"]))
        self.git("add", SIDECAR)
        saved = self.check("save", "--paths", "application.py", SIDECAR, tool="project_check")
        self.assertEqual(saved["backbone_review"]["state"], "current")
        self.assertEqual(self.check("gate", tool="project_check")["backbone_review"]["state"], "current")

    def test_rejects_checkout_node_and_oversize_record(self):
        executable = "node.exe" if os.name == "nt" else "node"
        candidate = self.repo / executable
        candidate.write_text("This fixture must never start", encoding="utf-8")
        candidate.chmod(0o755)
        git = Path(shutil.which("git")).parent
        env = {**os.environ, "PATH": os.pathsep.join((".", str(self.repo), str(git)))}
        unavailable = self.run_tool("backbone_review", "check", "--repo", str(self.repo), "--profile", PROFILE,
                                    code=2, env=env)
        self.assertEqual(unavailable["code"], "backbone_runtime")
        self.write(SIDECAR, {"oversize": "x" * (512 * 1024)})
        self.assertEqual(self.check("check", code=2)["code"], "backbone_record_size")

    def test_malformed_record_and_escaping_profile_leave_files_untouched(self):
        self.write(SIDECAR, {"unrelated": "keep"})
        original = (self.repo / SIDECAR).read_bytes()
        self.assertEqual(self.check("check", code=2)["state"], "invalid")
        self.record("baseline", "0" * 64, code=2)
        self.assertEqual((self.repo / SIDECAR).read_bytes(), original)
        profile = json.loads((self.repo / PROFILE).read_text(encoding="utf-8"))
        profile["backbone_review"]["record"] = "../outside.json"
        self.write(PROFILE, profile)
        self.assertEqual(self.check("check", code=2)["code"], "unsafe_path")


if __name__ == "__main__":
    unittest.main()
