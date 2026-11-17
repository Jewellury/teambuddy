#!/usr/bin/env python3
"""One project work ledger. Local changes are candidates; never push automatically."""
from __future__ import annotations

import argparse
import copy
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import uuid

SCHEMA = "team-work/v1"
ACTIONS = {"create", "start", "decision", "change", "handoff", "accept_handoff",
           "return_handoff", "result", "check", "accept", "feedback", "pause",
           "resume", "cancel_request", "confirm_stopped", "archive"}


class WorkError(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def need(condition, code, message):
    if not condition:
        raise WorkError(code, message)


def text_field(obj, key):
    value = obj.get(key)
    need(isinstance(value, str) and bool(value.strip()), "invalid_input", f"{key} must be nonempty text")
    return value


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(value):
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()


def read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        raise WorkError("unreadable_json", f"Cannot read JSON: {path}") from exc


def load(path):
    state = read_json(path)
    validate_structure(state)
    return state


def validate_structure(state):
    need(isinstance(state, dict) and state.get("schema") == SCHEMA,
         "invalid_ledger", "Unsupported work ledger schema")
    need(type(state.get("revision")) is int and state["revision"] >= 0
         and isinstance(state.get("works"), dict) and isinstance(state.get("operations"), dict)
         and isinstance(state.get("authority"), dict), "invalid_ledger", "Invalid work ledger")
    text_field(state, "project_id")
    text_field(state, "owner")


def git_mode(state):
    need(state["authority"].get("mode") == "git", "authority_mode",
         "Git actions refused: use the registered current authority; no offline fallback")


def atomic_write(path, value):
    path = Path(path)
    need(not path.is_symlink(), "unsafe_path", "Refuse replacing a symlink ledger")
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                         dir=path.parent, prefix=".work-", suffix=".tmp", delete=False) as out:
            temporary = out.name
            json.dump(value, out, ensure_ascii=False, indent=2, allow_nan=False)
            out.write("\n")
            out.flush()
            os.fsync(out.fileno())
        os.replace(temporary, path)
    finally:
        if temporary and os.path.exists(temporary):
            os.unlink(temporary)


@contextmanager
def locked(path, timeout=5.0):
    """A cooperative single-writer lock, never automatically steal a stale lock."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    lock = path.with_name(path.name + ".lock")
    token = uuid.uuid4().hex
    deadline = time.monotonic() + timeout
    while True:
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            break
        except FileExistsError:
            if time.monotonic() >= deadline:
                raise WorkError("locked", "Ledger has an active or abandoned lock; inspect its owner before recovery")
            time.sleep(0.03)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as out:
            json.dump({"pid": os.getpid(), "token": token}, out)
        yield
    finally:
        try:
            if read_json(lock).get("token") == token:
                lock.unlink()
        except (WorkError, FileNotFoundError):
            pass


def init(file, project_id, owner, remote=None, ref=None, apply=False):
    need(bool(project_id.strip()) and bool(owner.strip()), "invalid_input", "Project and owner required")
    need((remote is None) == (ref is None), "invalid_input", "remote and ref must be configured together")
    if ref:
        need(ref.startswith("refs/heads/") and len(ref) > 11, "invalid_ref", "Use a complete refs/heads/ branch")
    state = {"schema": SCHEMA, "project_id": project_id, "owner": owner, "revision": 0,
             "authority": {"mode": "git", "status": "local_candidate", "remote": remote, "ref": ref},
             "works": {}, "operations": {}}
    if not apply:
        need(not Path(file).exists(), "already_exists", "Ledger already exists; use query")
        return {"ok": True, "status": "preview", "state": state}
    with locked(file):
        if Path(file).exists():
            current = load(file)
            need(current.get("project_id") == project_id, "already_exists", "Existing ledger belongs to another project")
            need(current.get("owner") == owner and current.get("authority") == state["authority"],
                 "configuration_conflict", "Existing authority/owner differs; never overwrite on init")
            return {"ok": True, "status": "already_initialized", "revision": current["revision"]}
        atomic_write(file, state)
    return {"ok": True, "status": "local_candidate", "revision": 0, "project_id": project_id}


def validate_operation(op):
    need(isinstance(op, dict), "invalid_input", "Operation must be an object")
    for key in ("operation_id", "action", "work_id", "authorization_ref"):
        text_field(op, key)
    need(op["action"] in ACTIONS, "invalid_action", "Unknown work action")
    need(type(op.get("expected_revision")) is int and op["expected_revision"] >= 0,
         "invalid_input", "expected_revision must be a nonnegative integer")
    actor = op.get("actor")
    need(isinstance(actor, dict), "invalid_input", "actor is required")
    for key in ("member_id", "kind", "tool", "run_id"):
        text_field(actor, key)
    need(actor["kind"] in {"human", "ai"}, "invalid_input", "actor.kind must be human or ai")
    need(isinstance(op.get("payload"), dict), "invalid_input", "payload must be an object")


def evidence(payload):
    values = payload.get("evidence")
    need(isinstance(values, list) and values and all(isinstance(x, str) and x.strip() for x in values),
         "missing_evidence", "Provide nonempty evidence references")
    return values


def owned(work, actor):
    need(work["owner"] == actor["member_id"], "not_current_executor", "Action belongs to the current executor")


def current_requirement(work, payload):
    need(type(payload.get("requirement_revision")) is int and payload["requirement_revision"] == work["requirement_revision"],
         "requirement_changed", "Read the effective requirement; old evidence cannot directly satisfy a newer revision")


def find_by_id(items, item_id, kind):
    for item in items:
        if item["id"] == item_id:
            return item
    raise WorkError("not_found", f"{kind} not found")


def evolve(state, op):
    validate_operation(op)
    git_mode(state)  # Even an old retry must not bypass a changed authority mode.
    oid, wid, action, payload, actor = (op[k] for k in ("operation_id", "work_id", "action", "payload", "actor"))
    fingerprint = digest(op)
    prior = state["operations"].get(oid)
    if prior:
        need(prior["request_sha256"] == fingerprint, "operation_conflict", "Same operation_id with different content")
        return copy.deepcopy(prior["receipt"]), True
    need(op["expected_revision"] == state["revision"], "revision_conflict",
         f"Expected revision {op['expected_revision']}; current revision is {state['revision']}; reread and reconsider")
    if action == "create":
        need(wid not in state["works"], "work_exists", "Work ID already exists")
        title, owner, requirement = (text_field(payload, k) for k in ("title", "owner", "requirement"))
        work = {"id": wid, "title": title, "owner": owner, "status": "ready", "next_action": payload.get("next_action", "start"),
                "requirement_revision": 1, "requirements": [{"revision": 1, "text": requirement, "operation_id": oid}],
                "executions": [], "decisions": [], "handoffs": [], "results": [], "checks": [],
                "acceptances": [], "feedback": [], "cancellation": None}
        state["works"][wid] = work
    else:
        need(wid in state["works"], "not_found", "Work ID not found")
        work = state["works"][wid]
        need(work["status"] != "archived", "terminal_state", "Archived work is read-only; open a related new work item")
        need(work["status"] != "cancelled" or action in {"feedback", "archive"},
             "terminal_state", "Stopped/cancelled work cannot resume silently")
        if action in {"start", "handoff", "result", "pause", "resume", "confirm_stopped"}:
            owned(work, actor)
        record = {"id": oid, "actor": copy.deepcopy(actor), "authorization_ref": op["authorization_ref"]}
        if action in {"start", "resume"}:
            current_requirement(work, payload)
            need(not work["cancellation"], "cancellation_pending", "Resolve cancellation before starting/resuming")
            allowed = {"ready", "running", "needs_rework"} if action == "start" else {"paused"}
            need(work["status"] in allowed, "invalid_transition", "Work is not in a start/resume state")
            work["executions"].append({**record, "requirement_revision": work["requirement_revision"], "context_ref": text_field(payload, "context_ref")})
            work["status"] = "running"
        elif action == "decision":
            kind = payload.get("kind", "decision")
            need(kind in {"suggestion", "decision"}, "invalid_input", "Decision kind must be suggestion or decision")
            work["decisions"].append({**record, "kind": kind, "text": text_field(payload, "text"),
                                      "requirement_revision": work["requirement_revision"]})
        elif action == "change":
            current_requirement(work, payload)
            new_requirement, impact = text_field(payload, "requirement"), text_field(payload, "impact")
            decision = find_by_id(work["decisions"], text_field(payload, "decision_id"), "decision")
            need(decision["kind"] == "decision", "unaccepted_suggestion", "A suggestion does not change the effective requirement")
            need(decision["requirement_revision"] == work["requirement_revision"], "decision_stale", "Use a decision for the current requirement revision")
            work["requirement_revision"] += 1
            work["requirements"].append({"revision": work["requirement_revision"], "text": new_requirement,
                                          "impact": impact, "decision_id": decision["id"], "operation_id": oid})
            work["status"] = "needs_rework" if work["status"] not in {"ready", "paused"} else work["status"]
        elif action == "handoff":
            need(work["status"] not in {"accepted", "cancelled"}, "invalid_transition", "Completed work is not a new handoff")
            need(not any(h["status"] == "offered" for h in work["handoffs"]), "handoff_pending", "Resolve the pending handoff first")
            recipient = text_field(payload, "to")
            need(recipient != work["owner"], "invalid_input", "Handoff recipient must differ from current executor")
            work["handoffs"].append({**record, "from": work["owner"], "to": recipient, "status": "offered",
                                     "requirement_revision": work["requirement_revision"], "context_ref": text_field(payload, "context_ref"),
                                     "next_action": text_field(payload, "next_action")})
        elif action in {"accept_handoff", "return_handoff"}:
            handoff = find_by_id(work["handoffs"], text_field(payload, "handoff_id"), "handoff")
            need(handoff["status"] == "offered" and work["owner"] == handoff["from"],
                 "handoff_closed", "Handoff is no longer available")
            need(actor["member_id"] == handoff["to"], "wrong_recipient", "Only the named recipient can accept or return")
            if action == "accept_handoff":
                current_requirement(work, payload)
                need(handoff["requirement_revision"] == work["requirement_revision"], "handoff_stale", "Requirement changed after offer; return and prepare an updated handoff")
                work["owner"] = handoff["to"]
                work["next_action"] = handoff["next_action"]
                handoff["status"] = "accepted"
            else:
                handoff["status"] = "returned"
                handoff["reason"] = text_field(payload, "reason")
            handoff["response"] = record
        elif action == "result":
            current_requirement(work, payload)
            need(work["status"] in {"running", "needs_rework", "submitted"}, "invalid_transition", "Start the work before submitting a result")
            work["results"].append({**record, "requirement_revision": work["requirement_revision"],
                                    "summary": text_field(payload, "summary"), "evidence": evidence(payload)})
            work["status"] = "submitted"
        elif action == "check":
            result = find_by_id(work["results"], text_field(payload, "result_id"), "result")
            current_requirement(work, result)
            stage, outcome = text_field(payload, "stage"), text_field(payload, "outcome")
            need(stage in {"review", "merge", "integration"}, "invalid_input", "stage must be review, merge or integration")
            need(outcome in {"passed", "failed", "not_applicable"}, "invalid_input", "Invalid check outcome")
            refs = [] if outcome == "not_applicable" else evidence(payload)
            reason = text_field(payload, "reason")
            work["checks"].append({**record, "result_id": result["id"], "stage": stage, "outcome": outcome, "evidence": refs, "reason": reason})
            if outcome == "failed":
                work["status"] = "needs_rework"
                work["next_action"] = text_field(payload, "next_action")
        elif action == "accept":
            current_requirement(work, payload)
            result = find_by_id(work["results"], text_field(payload, "result_id"), "result")
            current_requirement(work, result)
            need(work["status"] == "submitted", "invalid_transition", "Only a submitted current result can be accepted")
            need(not work["cancellation"], "cancellation_pending", "Do not accept while cancellation is pending")
            latest = {c["stage"]: c for c in work["checks"] if c["result_id"] == result["id"]}
            need(all(stage in latest and latest[stage]["outcome"] in {"passed", "not_applicable"}
                     for stage in ("review", "merge", "integration")), "checks_incomplete",
                 "Review, merge and integration must each have a passed or explained not-applicable check")
            work["acceptances"].append({**record, "result_id": result["id"], "requirement_revision": work["requirement_revision"],
                                        "summary": text_field(payload, "summary"), "evidence": evidence(payload)})
            work["status"] = "accepted"
        elif action == "feedback":
            work["feedback"].append({**record, "text": text_field(payload, "text"), "evidence": evidence(payload),
                                     "next_owner": text_field(payload, "next_owner"), "next_action": text_field(payload, "next_action")})
        elif action == "pause":
            need(work["status"] in {"running", "ready", "needs_rework"}, "invalid_transition", "Cannot pause this work")
            work["status"] = "paused"
            work["next_action"] = text_field(payload, "reason")
        elif action == "cancel_request":
            need(not work["cancellation"] and work["status"] != "accepted", "invalid_transition", "Cannot request cancellation in this state")
            work["cancellation"] = {**record, "status": "requested", "reason": text_field(payload, "reason")}
        elif action == "confirm_stopped":
            need(work["cancellation"] and work["cancellation"]["status"] == "requested",
                 "invalid_transition", "No pending cancellation to confirm")
            work["cancellation"]["confirmation"] = {**record, "evidence": evidence(payload)}
            work["cancellation"]["status"] = "confirmed_stopped"
            work["status"] = "cancelled"
        elif action == "archive":
            need(work["status"] in {"accepted", "cancelled"}, "invalid_transition", "Only accepted or confirmed-stopped work can be archived")
            work["status"] = "archived"
            work["archive"] = {**record, "summary": text_field(payload, "summary"), "evidence": evidence(payload)}
    state["revision"] += 1
    receipt = {"operation_id": oid, "request_sha256": fingerprint, "project_id": state["project_id"],
               "work_id": wid, "revision": state["revision"], "status": "local_candidate"}
    state["operations"][oid] = {"request": copy.deepcopy(op), "request_sha256": fingerprint, "receipt": receipt}
    return receipt, False


def validate_history(state):
    """Replaying operations catches text merges that invent two successful claims."""
    validate_structure(state)
    rebuilt = {"schema": SCHEMA, "project_id": state["project_id"], "owner": state["owner"],
               "revision": 0, "authority": {**state["authority"], "mode": "git"}, "works": {}, "operations": {}}
    try:
        records = sorted(state["operations"].items(), key=lambda pair: pair[1]["receipt"]["revision"])
        for key, record in records:
            need(record["request"]["operation_id"] == key, "invalid_history", "Operation key differs from its request")
            receipt, replay = evolve(rebuilt, record["request"])
            need(not replay and receipt == record["receipt"] and rebuilt["operations"][key] == record,
                 "invalid_history", "Recorded operation does not reproduce its receipt")
        need(rebuilt["revision"] == state["revision"] and rebuilt["works"] == state["works"],
             "invalid_history", "Work state differs from its operation history")
    except (KeyError, TypeError, ValueError, WorkError) as exc:
        raise WorkError("invalid_history", "Ledger history cannot be replayed; do not resolve business conflicts with text merges") from exc


def apply_operation(file, operation, apply=False):
    def perform():
        state = load(file)
        validate_history(state)
        receipt, replay = evolve(state, operation)
        if apply and not replay:
            atomic_write(file, state)
        return {"ok": True, "status": "local_candidate" if apply else "preview", "replayed": replay, "receipt": receipt}
    if apply:
        with locked(file):
            return perform()
    return perform()


def query(file, operation_id=None, work_id=None):
    state = load(file)
    if operation_id:
        record = state["operations"].get(operation_id)
        return {"ok": True, "status": "local_candidate" if record else "not_found_locally",
                "operation": record, "next_action": "verify-shared before retrying an unknown remote result"}
    if work_id:
        need(work_id in state["works"], "not_found", "Work ID not found")
        return {"ok": True, "status": "local_candidate", "revision": state["revision"], "work": state["works"][work_id]}
    return {"ok": True, "status": "local_candidate", "state": state}


def git(repo, *args):
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "Never"}
    result = subprocess.run(["git", "-c", f"safe.directory={Path(repo).resolve().as_posix()}", "-C", str(repo), *args],
                            capture_output=True, text=True, encoding="utf-8", errors="replace", env=env, timeout=60)
    need(result.returncode == 0, "git_failed", "Git read failed; check the configured repository/ref and access (no shared receipt)")
    return result.stdout.strip()


def verify_shared(file, repo, operation_id):
    state = load(file)
    git_mode(state)
    authority = state["authority"]
    remote, ref = authority.get("remote"), authority.get("ref")
    need(isinstance(remote, str) and remote and not remote.startswith("-") and isinstance(ref, str)
         and ref.startswith("refs/heads/"), "authority_unconfigured", "Configure the registered remote URL and full branch ref")
    repo = Path(repo).resolve()
    need(Path(git(repo, "rev-parse", "--show-toplevel")).resolve() == repo, "invalid_repo", "repo must be the working tree root")
    try:
        relative = Path(file).resolve().relative_to(repo).as_posix()
    except ValueError as exc:
        raise WorkError("invalid_repo", "Ledger must be inside the specified repository") from exc
    # An isolated fetch always contacts the configured remote. Never trust tracking refs.
    with tempfile.TemporaryDirectory(prefix=".work-verify-", dir=Path(file).resolve().parent) as temporary:
        git(temporary, "init", "--bare", "--quiet")
        git(temporary, "fetch", "--quiet", "--no-tags", "--depth=1", remote, ref)
        commit = git(temporary, "rev-parse", "FETCH_HEAD^{commit}")
        observed = git(temporary, "ls-remote", "--refs", remote, ref).splitlines()
        heads = [line.split()[0] for line in observed if len(line.split()) == 2 and line.split()[1] == ref]
        need(heads == [commit], "remote_changed", "Remote ref changed during verification; reread before claiming success")
        try:
            shared = json.loads(git(temporary, "show", f"{commit}:{relative}"))
        except ValueError as exc:
            raise WorkError("invalid_shared_ledger", "Remote ledger is not valid JSON") from exc
    validate_structure(shared)
    need(shared.get("project_id") == state["project_id"],
         "shared_mismatch", "Remote ledger does not match the registered project")
    need(shared.get("authority", {}).get("mode") == "git", "authority_mode", "Remote authority has changed; refuse the old Git entry")
    need(all(shared["authority"].get(k) == authority.get(k) for k in ("remote", "ref")),
         "authority_changed", "Remote authority configuration changed; reconcile the project entry")
    validate_history(shared)
    found = shared.get("operations", {}).get(operation_id)
    need(found is not None, "not_shared", "Operation is absent from the current remote branch; keep it pending")
    need(digest(found.get("request")) == found.get("request_sha256")
         and found.get("receipt", {}).get("request_sha256") == found.get("request_sha256")
         and found.get("request", {}).get("operation_id") == operation_id,
         "invalid_shared_receipt", "Remote operation and receipt are inconsistent")
    local = state["operations"].get(operation_id)
    need(local is None or local.get("request_sha256") == found["request_sha256"],
         "operation_conflict", "Remote has different content for the same operation_id")
    return {"ok": True, "status": "shared_verified", "operation_id": operation_id,
            "request_sha256": found["request_sha256"], "remote_commit": commit, "ref": ref,
            "receipt": found["receipt"], "operation": found["request"],
            "scope": "Observed remote commit only; not proof of authorization or independently verified evidence"}


class JsonArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        print(json.dumps({"ok": False, "error": {"code": "invalid_arguments", "message": message}}, ensure_ascii=True))
        raise SystemExit(2)


def main(argv=None):
    parser = JsonArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("init", help="Preview/create a single project ledger")
    p.add_argument("--file", required=True)
    p.add_argument("--project-id", required=True)
    p.add_argument("--owner", required=True)
    p.add_argument("--remote")
    p.add_argument("--ref")
    p.add_argument("--apply", action="store_true")
    p = sub.add_parser("apply", help="Preview/apply a stable operation; writes remain local candidates")
    p.add_argument("--file", required=True)
    p.add_argument("--operation", required=True, help="UTF-8 JSON operation file")
    p.add_argument("--apply", action="store_true")
    p = sub.add_parser("query", help="Inspect local records; does not prove remote completion")
    p.add_argument("--file", required=True)
    group = p.add_mutually_exclusive_group()
    group.add_argument("--operation-id")
    group.add_argument("--work-id")
    p = sub.add_parser("verify-shared", help="Read the actual registered remote branch; never pushes")
    p.add_argument("--file", required=True)
    p.add_argument("--repo", required=True)
    p.add_argument("--operation-id", required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            result = init(args.file, args.project_id, args.owner, args.remote, args.ref, args.apply)
        elif args.command == "apply":
            result = apply_operation(args.file, read_json(args.operation), args.apply)
        elif args.command == "query":
            result = query(args.file, args.operation_id, args.work_id)
        else:
            result = verify_shared(args.file, args.repo, args.operation_id)
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
        return 0
    except (WorkError, OSError, ValueError, subprocess.TimeoutExpired) as exc:
        print(json.dumps({"ok": False, "error": {"code": getattr(exc, "code", "io_error"), "message": str(exc)}}, ensure_ascii=True))
        return 1


if __name__ == "__main__":
    sys.exit(main())
