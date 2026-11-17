"""Behavior tests use owned temporary ledgers and real local Git remotes only."""
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "work.py"
spec = importlib.util.spec_from_file_location("work_tool", SCRIPT)
work = importlib.util.module_from_spec(spec)
spec.loader.exec_module(work)


class LedgerTest(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / ".tmp"
        scratch.mkdir(exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="test-work-", dir=scratch)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.file = self.root / "work.json"
        work.init(self.file, "sample", "alice", apply=True)
        self.seq = 0

    def operation(self, action, payload, member="alice", expected=None, operation_id=None):
        self.seq += 1
        return {"operation_id": operation_id or f"op-{self.seq}", "expected_revision": work.load(self.file)["revision"] if expected is None else expected,
                "action": action, "work_id": "W-1", "actor": {"member_id": member, "kind": "ai", "tool": "synthetic-cli", "run_id": f"run-{self.seq}"},
                "authorization_ref": "synthetic-conversation:authorized-action", "payload": payload}

    def act(self, action, payload, member="alice", **kwargs):
        op = self.operation(action, payload, member, **kwargs)
        return work.apply_operation(self.file, op, apply=True), op

    def create(self):
        return self.act("create", {"title": "Synthetic work", "owner": "alice", "requirement": "R1: deliver the report"})

    def start(self, revision=1):
        return self.act("start", {"requirement_revision": revision, "context_ref": "docs/context.md"})

    def result(self, revision=1):
        return self.act("result", {"requirement_revision": revision, "summary": "Report prepared", "evidence": ["git:abc:report.md"]})[1]["operation_id"]

    def assert_error(self, code, fn, *args, **kwargs):
        with self.assertRaises(work.WorkError) as raised:
            fn(*args, **kwargs)
        self.assertEqual(raised.exception.code, code)

    def test_preview_is_read_only_and_missing_auth_rejected(self):
        absent = self.root / "absent.json"
        self.assertEqual(work.init(absent, "other", "alice")["status"], "preview")
        self.assertFalse(absent.exists())
        before = self.file.read_bytes()
        op = self.operation("create", {"title": "Work", "owner": "alice", "requirement": "R1"})
        self.assertEqual(work.apply_operation(self.file, op)["status"], "preview")
        self.assertEqual(before, self.file.read_bytes())
        op.pop("authorization_ref")
        self.assert_error("invalid_input", work.apply_operation, self.file, op, True)

    def test_idempotence_conflict_and_stale_revision(self):
        first, op = self.create()
        second = work.apply_operation(self.file, op, apply=True)
        self.assertTrue(second["replayed"])
        self.assertEqual(first["receipt"], second["receipt"])
        changed = copy.deepcopy(op)
        changed["payload"]["title"] = "different"
        self.assert_error("operation_conflict", work.apply_operation, self.file, changed, True)
        stale = self.operation("start", {"requirement_revision": 1, "context_ref": "context"}, expected=0)
        self.assert_error("revision_conflict", work.apply_operation, self.file, stale, True)
        self.assertEqual(work.load(self.file)["revision"], 1)

    def test_handoff_owner_retained_until_accept_and_return(self):
        self.create()
        _, offer = self.act("handoff", {"to": "bob", "context_ref": "handoff.md", "next_action": "Review report"})
        ledger = work.load(self.file)
        self.assertEqual(ledger["works"]["W-1"]["owner"], "alice")
        wrong = self.operation("accept_handoff", {"handoff_id": offer["operation_id"], "requirement_revision": 1}, member="carol")
        self.assert_error("wrong_recipient", work.apply_operation, self.file, wrong, True)
        self.act("return_handoff", {"handoff_id": offer["operation_id"], "reason": "Missing evidence"}, member="bob")
        self.assertEqual(work.load(self.file)["works"]["W-1"]["owner"], "alice")
        _, fresh = self.act("handoff", {"to": "bob", "context_ref": "updated.md", "next_action": "Review"})
        self.act("accept_handoff", {"handoff_id": fresh["operation_id"], "requirement_revision": 1}, member="bob")
        current = work.load(self.file)["works"]["W-1"]
        self.assertEqual(current["owner"], "bob")
        self.assertEqual(current["requirement_revision"], 1)

    def test_two_processes_can_only_accept_once(self):
        self.create()
        _, offer = self.act("handoff", {"to": "bob", "context_ref": "context.md", "next_action": "Build"})
        commands = []
        for name in ("first", "second"):
            op = self.operation("accept_handoff", {"handoff_id": offer["operation_id"], "requirement_revision": 1}, member="bob", operation_id=name)
            opfile = self.root / (name + ".json")
            work.atomic_write(opfile, op)
            commands.append([sys.executable, str(SCRIPT), "apply", "--file", str(self.file), "--operation", str(opfile), "--apply"])
        processes = [subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8") for command in commands]
        outputs = [process.communicate(timeout=20) for process in processes]
        self.assertEqual(sorted(p.returncode for p in processes), [0, 1], outputs)
        ledger = work.load(self.file)
        self.assertEqual(ledger["revision"], 3)
        self.assertEqual(ledger["works"]["W-1"]["owner"], "bob")
        self.assertEqual(sum(name in ledger["operations"] for name in ("first", "second")), 1)
        work.validate_history(ledger)

    def test_change_rejects_old_result_and_stale_handoff(self):
        self.create()
        self.start()
        result_id = self.result()
        _, offer = self.act("handoff", {"to": "bob", "context_ref": "context", "next_action": "Review"})
        _, decision = self.act("decision", {"kind": "decision", "text": "R2 changes the acceptance criterion"})
        self.act("change", {"requirement_revision": 1, "requirement": "R2: add comparison", "impact": "Existing report needs comparison", "decision_id": decision["operation_id"]})
        accept = self.operation("accept", {"requirement_revision": 2, "result_id": result_id, "summary": "Accept", "evidence": ["review"]})
        self.assert_error("requirement_changed", work.apply_operation, self.file, accept, True)
        handoff = self.operation("accept_handoff", {"requirement_revision": 2, "handoff_id": offer["operation_id"]}, member="bob")
        self.assert_error("handoff_stale", work.apply_operation, self.file, handoff, True)
        self.assertEqual(work.load(self.file)["works"]["W-1"]["status"], "needs_rework")

    def test_suggestion_does_not_change_requirement(self):
        self.create()
        _, suggestion = self.act("decision", {"kind": "suggestion", "text": "Maybe R2"})
        op = self.operation("change", {"requirement_revision": 1, "requirement": "R2", "impact": "Change", "decision_id": suggestion["operation_id"]})
        self.assert_error("unaccepted_suggestion", work.apply_operation, self.file, op, True)
        self.assertEqual(work.load(self.file)["works"]["W-1"]["requirement_revision"], 1)

    def test_full_delivery_feedback_archive(self):
        self.create()
        self.start()
        result_id = self.result()
        accept_payload = {"requirement_revision": 1, "result_id": result_id, "summary": "Report meets R1", "evidence": ["review:report"]}
        self.assert_error("checks_incomplete", work.apply_operation, self.file, self.operation("accept", accept_payload), True)
        self.act("check", {"result_id": result_id, "stage": "review", "outcome": "passed", "reason": "Compared with requirement", "evidence": ["review.md"]}, member="reviewer")
        for stage in ("merge", "integration"):
            self.act("check", {"result_id": result_id, "stage": stage, "outcome": "not_applicable", "reason": "Research-only report; no executable change"}, member="reviewer")
        self.act("accept", accept_payload, member="owner")
        self.act("feedback", {"text": "Readers understood it", "evidence": ["trial-feedback.md"], "next_owner": "alice", "next_action": "Reuse explanation in next work"})
        self.act("archive", {"summary": "Done and feedback captured", "evidence": ["report.md"]})
        state = work.load(self.file)
        self.assertEqual(state["works"]["W-1"]["status"], "archived")
        work.validate_history(state)

    def test_cancel_request_not_stop_and_pause_resume(self):
        self.create()
        self.start()
        self.act("pause", {"reason": "Await clarification"})
        self.act("resume", {"requirement_revision": 1, "context_ref": "clarification.md"})
        self.act("cancel_request", {"reason": "No longer required"}, member="owner")
        state = work.load(self.file)["works"]["W-1"]
        self.assertEqual(state["status"], "running")
        self.assertEqual(state["cancellation"]["status"], "requested")
        self.act("confirm_stopped", {"evidence": ["execution-stop-receipt.md"]})
        self.assertEqual(work.load(self.file)["works"]["W-1"]["status"], "cancelled")

    def test_mode_fence_even_on_old_retry_and_invalid_manual_merge(self):
        _, op = self.create()
        state = work.load(self.file)
        state["authority"]["mode"] = "thoth"
        work.atomic_write(self.file, state)
        self.assert_error("authority_mode", work.apply_operation, self.file, op, True)
        state["authority"]["mode"] = "git"
        state["works"]["W-1"]["owner"] = "invented-by-text-merge"
        work.atomic_write(self.file, state)
        self.assert_error("invalid_history", work.apply_operation, self.file, op, True)

    def test_abandoned_lock_is_not_stolen(self):
        lock = self.file.with_name(self.file.name + ".lock")
        lock.write_text('{"pid":999999,"token":"unknown"}', encoding="utf-8")
        with self.assertRaises(work.WorkError) as raised:
            with work.locked(self.file, timeout=0.01):
                self.fail("must not acquire")
        self.assertEqual(raised.exception.code, "locked")
        self.assertTrue(lock.exists())

    def test_missing_local_result_stays_unknown(self):
        result = work.query(self.file, operation_id="unseen")
        self.assertEqual(result["status"], "not_found_locally")
        self.assertIn("verify-shared", result["next_action"])

    def test_unicode_cli_and_json_errors(self):
        file = self.root / "协作🙂" / "工作.json"
        result = subprocess.run([sys.executable, str(SCRIPT), "init", "--file", str(file), "--project-id", "研究🙂", "--owner", "小王", "--apply"],
                                capture_output=True, text=True, encoding="ascii", timeout=20)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["project_id"], "研究🙂")
        self.assertEqual(work.load(file)["owner"], "小王")
        bad = subprocess.run([sys.executable, str(SCRIPT), "apply", "--file", str(file)],
                             capture_output=True, text=True, encoding="ascii", timeout=20)
        self.assertEqual(bad.returncode, 2)
        self.assertEqual(json.loads(bad.stdout)["error"]["code"], "invalid_arguments")


class SharedGitTest(LedgerTest):
    """Inherited ledger tests also run inside a real repository context."""
    def setUp(self):
        super().setUp()
        self.remote = self.root / "remote.git"
        self.repo = self.root / "repo"
        self.remote.mkdir()
        work.git(self.remote, "init", "--bare", "--quiet")
        self.repo.mkdir()
        work.git(self.repo, "init", "--quiet", "-b", "main")
        work.git(self.repo, "config", "user.email", "synthetic@example.invalid")
        work.git(self.repo, "config", "user.name", "Synthetic test")
        self.file = self.repo / "ai-workplace" / "work.json"
        work.init(self.file, "sample", "alice", str(self.remote), "refs/heads/main", apply=True)
        work.git(self.repo, "remote", "add", "origin", str(self.remote))
        self.commit("initial")
        work.git(self.repo, "push", "--quiet", "origin", "HEAD:refs/heads/main")

    def commit(self, message):
        work.git(self.repo, "add", "--", "ai-workplace/work.json")
        work.git(self.repo, "commit", "--quiet", "-m", message)

    def test_local_commit_and_tracking_cache_do_not_prove_shared(self):
        _, op = self.create()
        self.commit("local candidate")
        work.git(self.repo, "update-ref", "refs/remotes/origin/main", "HEAD")
        self.assert_error("not_shared", work.verify_shared, self.file, self.repo, op["operation_id"])
        work.git(self.repo, "push", "--quiet", "origin", "HEAD:refs/heads/main")
        receipt = work.verify_shared(self.file, self.repo, op["operation_id"])
        self.assertEqual(receipt["status"], "shared_verified")
        self.assertEqual(receipt["remote_commit"], work.git(self.repo, "rev-parse", "HEAD"))
        self.assertEqual(work.query(self.file, operation_id=op["operation_id"])["status"], "local_candidate")

    def test_unknown_remote_success_found_without_local_operation(self):
        before = self.file.read_bytes()
        _, op = self.create()
        self.commit("shared operation")
        work.git(self.repo, "push", "--quiet", "origin", "HEAD:refs/heads/main")
        self.file.write_bytes(before)
        self.assertEqual(work.query(self.file, operation_id=op["operation_id"])["status"], "not_found_locally")
        result = work.verify_shared(self.file, self.repo, op["operation_id"])
        self.assertEqual(result["operation"], op)
        self.assertEqual(result["status"], "shared_verified")

    def test_unreachable_remote_does_not_use_cached_success(self):
        _, op = self.create()
        self.commit("candidate")
        work.git(self.repo, "push", "--quiet", "origin", "HEAD:refs/heads/main")
        work.verify_shared(self.file, self.repo, op["operation_id"])
        self.remote.rename(self.root / "offline.git")
        self.assert_error("git_failed", work.verify_shared, self.file, self.repo, op["operation_id"])

    def test_remote_authority_change_blocks_stale_git_client(self):
        _, op = self.create()
        stale = self.file.read_bytes()
        state = work.load(self.file)
        state["authority"]["mode"] = "thoth"
        work.atomic_write(self.file, state)
        self.commit("switch authority fixture only")
        work.git(self.repo, "push", "--quiet", "origin", "HEAD:refs/heads/main")
        self.file.write_bytes(stale)
        self.assert_error("authority_mode", work.verify_shared, self.file, self.repo, op["operation_id"])

    def test_actual_non_fast_forward_rejection_then_business_recheck(self):
        self.create()
        _, offer = self.act("handoff", {"to": "bob", "context_ref": "handoff.md", "next_action": "Build"})
        self.commit("offer")
        work.git(self.repo, "push", "--quiet", "origin", "HEAD:refs/heads/main")
        other = self.root / "other"
        work.git(self.root, "clone", "--quiet", "--branch", "main", str(self.remote), str(other))
        work.git(other, "config", "user.email", "synthetic@example.invalid")
        work.git(other, "config", "user.name", "Synthetic second integrator")
        otherfile = other / "ai-workplace" / "work.json"
        first = self.operation("accept_handoff", {"handoff_id": offer["operation_id"], "requirement_revision": 1}, member="bob", operation_id="accept-a")
        second = copy.deepcopy(first)
        second["operation_id"] = "accept-b"
        second["actor"]["run_id"] = "another-run"
        work.apply_operation(self.file, first, True)
        work.apply_operation(otherfile, second, True)
        self.commit("first acceptance")
        work.git(other, "add", "--", "ai-workplace/work.json")
        work.git(other, "commit", "--quiet", "-m", "second acceptance candidate")
        work.git(self.repo, "push", "--quiet", "origin", "HEAD:refs/heads/main")
        self.assert_error("git_failed", work.git, other, "push", "--quiet", "origin", "HEAD:refs/heads/main")
        self.assert_error("not_shared", work.verify_shared, otherfile, other, "accept-b")
        self.assertEqual(work.verify_shared(self.file, self.repo, "accept-a")["status"], "shared_verified")
        # Re-read the winner; updating expected_revision alone cannot reaccept a closed handoff.
        candidate = copy.deepcopy(second)
        candidate["expected_revision"] = work.load(self.file)["revision"]
        self.assert_error("handoff_closed", work.apply_operation, self.file, candidate, True)

    def test_shared_text_merge_cannot_invent_a_second_acceptance(self):
        self.create()
        _, offer = self.act("handoff", {"to": "bob", "context_ref": "context", "next_action": "Build"})
        _, accepted = self.act("accept_handoff", {"handoff_id": offer["operation_id"], "requirement_revision": 1}, member="bob")
        state = work.load(self.file)
        invented = copy.deepcopy(state["operations"][accepted["operation_id"]])
        invented["request"]["operation_id"] = "text-merged-second-claim"
        invented["request_sha256"] = work.digest(invented["request"])
        invented["receipt"]["operation_id"] = invented["request"]["operation_id"]
        invented["receipt"]["request_sha256"] = invented["request_sha256"]
        state["operations"]["text-merged-second-claim"] = invented
        work.atomic_write(self.file, state)
        self.commit("invalid business merge fixture")
        work.git(self.repo, "push", "--quiet", "origin", "HEAD:refs/heads/main")
        self.assert_error("invalid_history", work.verify_shared, self.file, self.repo, "text-merged-second-claim")


if __name__ == "__main__":
    unittest.main()
