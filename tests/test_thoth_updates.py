import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from contextlib import closing, contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest.mock import patch


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import thoth_updates as inbox


TOKEN = "T" * 43
NEW_TOKEN = "R" * 43
PROJECT = "project-1"
WORKSPACE = "workspace-1"
CONTEXT = "context-1"
BODY = "Synthetic response text for the original work item."


@contextmanager
def credential(value):
    previous = os.environ.get("THOTH_MCP_TOKEN")
    os.environ["THOTH_MCP_TOKEN"] = value
    try:
        yield
    finally:
        if previous is None:
            os.environ.pop("THOTH_MCP_TOKEN", None)
        else:
            os.environ["THOTH_MCP_TOKEN"] = previous


def note(identifier, *, project=PROJECT, workspace=WORKSPACE, body=BODY):
    quote = "source quote"
    return {
        "id": identifier, "projectId": project, "workspaceId": workspace,
        "commit": "a" * 40, "path": "ai-workplace/work.json", "snapshotId": "snapshot-1",
        "sourceId": "source-1", "selection": {"kind": "item", "itemId": "W-1", "field": "status"},
        "surface": "value", "quote": quote, "startOffset": 0, "endOffset": len(quote),
        "body": body, "operationId": f"operation-{identifier}",
        "contentHash": "b" * 64, "startLine": None, "endLine": None,
        "jsonPointer": "/work_items/0/status",
        "actor": {"kind": "human", "memberId": "member-1", "credentialId": "credential-1"},
        "authorLogin": "fixture", "createdAt": "2026-01-01T00:00:00.000Z",
    }


def response(*entries, cursor=None, more=False, structured=False, error=None):
    payload = {"annotations": list(entries), "checkpointCursor": cursor, "hasMore": more}
    if error:
        payload = {"code": error, "error": BODY}
    if structured:
        return {"structuredContent": payload, "isError": error is not None}
    return {"content": [{"type": "text", "text": json.dumps(payload)}], "isError": error is not None}


@contextmanager
def serve(reply):
    requests = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            requests.append((self.path, dict(self.headers), request))
            method = request["method"]
            if method == "initialize":
                code, headers, value = 200, {}, {"protocolVersion": inbox.PROTOCOL}
            elif method == "notifications/initialized":
                code, headers, value = 202, {}, None
            else:
                code, headers, value = reply(request["params"])
            if code == 200:
                value = {"jsonrpc": "2.0", "id": request["id"], "result": value}
            encoded = json.dumps(value).encode("utf-8") if value is not None else b""
            try:
                self.send_response(code)
                self.send_header("Content-Length", str(len(encoded)))
                self.send_header("Content-Type", "application/json")
                for key, header in headers.items():
                    self.send_header(key, header)
                self.end_headers()
                self.wfile.write(encoded)
            except OSError:
                # The absolute budget intentionally disconnects slow fixture responses.
                pass

        def log_message(self, *args):
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        worker = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
        worker.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}", requests
        finally:
            server.shutdown()
            worker.join()


class ThothUpdatesTests(unittest.TestCase):
    def setUp(self):
        self.repo = Path(self.enterContext(tempfile.TemporaryDirectory())) / "fixture"
        self.repo.mkdir()
        self.enterContext(credential(TOKEN))
        self.git("init", "-q")
        (self.repo / ".gitignore").write_text(".local/\n", encoding="utf-8")

    def git(self, *arguments):
        run = subprocess.run(["git", "-C", str(self.repo), *arguments], capture_output=True)
        self.assertEqual(run.returncode, 0, run.stderr.decode("utf-8", "replace"))
        return run

    def configure(self, origin, context=CONTEXT, workspace=WORKSPACE, *, replace=False):
        return inbox.configure(self.repo, PROJECT, context, origin, workspace,
                               fixture=True, replace=replace)

    def collect(self, context=CONTEXT):
        return inbox.collect(self.repo, PROJECT, context)

    def database(self, context=CONTEXT):
        return inbox.inbox_path(self.repo, PROJECT, context)

    def saved(self, context=CONTEXT):
        with closing(sqlite3.connect(self.database(context))) as db:
            cursor, more = db.execute("SELECT cursor, has_more FROM connection").fetchone()
            notes = db.execute("SELECT id, payload, resolution FROM annotations ORDER BY rowid").fetchall()
        return cursor, more, notes

    def test_real_http_pages_deduplicate_and_resolve_locally(self):
        pages = {
            None: response(note("a1"), cursor="a1", more=True),
            "a1": response(note("a1"), note("a2"), cursor="a2", more=True, structured=True),
            "a2": response(cursor="a2"),
        }
        with serve(lambda params: (200, {}, pages[params["arguments"].get("cursor")])) as (origin, sent):
            self.assertEqual(self.configure(origin)["status"], "local_only")
            self.assertEqual(len(sent), 0)
            value = self.collect()
            self.assertEqual(value["status"], "ok")
            self.assertFalse(value["has_more"])
            self.assertEqual(value["pending_count"], 2)
            self.assertEqual([row["id"] for row in value["pending"]], ["a2", "a1"])
            self.assertEqual(value["pending"][0]["commit"], "a" * 40)
            self.assertEqual(value["pending"][0]["jsonPointer"], "/work_items/0/status")
            self.assertNotIn(BODY, json.dumps(value))
            self.assertEqual(self.saved()[0], "a2")
            self.assertEqual(json.loads(self.saved()[2][0][1])["body"], BODY)
            self.assertEqual([call[2]["method"] for call in sent],
                             ["initialize", "notifications/initialized"] + ["tools/call"] * 3)
            for index, (path, headers, request) in enumerate(sent):
                self.assertEqual(path, "/mcp/collaboration")
                self.assertEqual(headers["Authorization"], f"Bearer {TOKEN}")
                self.assertEqual(headers["Accept"], "application/json, text/event-stream")
                if index > 0:
                    self.assertEqual(headers["MCP-Protocol-Version"], inbox.PROTOCOL)
                if index > 1:
                    self.assertEqual(request["params"]["name"], "collaboration_annotation_updates")
                    scope = {"projectId": PROJECT, "workspaceId": WORKSPACE}
                    if index > 2:
                        scope["cursor"] = f"a{index - 2}"
                    self.assertEqual(request["params"]["arguments"], scope)
            result = inbox.local_action(self.repo, PROJECT, CONTEXT, "a1", "Replied at W-1.")
            self.assertEqual(result["status"], "resolved")
            self.assertEqual(len(sent), 5)
            self.assertEqual(self.saved()[2][0][2], "Replied at W-1.")
            pages["a2"] = response(note("a1"), note("a3"), cursor="a3")
            pages["a3"] = response(cursor="a3")
            self.assertEqual([row["id"] for row in self.collect()["pending"]], ["a3", "a2"])
            self.assertEqual(self.saved()[2][0][2], "Replied at W-1.")
            self.assertNotIn(TOKEN.encode(), self.database().read_bytes())

    def test_page_limit_leaves_a_continue_entry(self):
        def reply(params):
            cursor = params["arguments"].get("cursor", "0")
            following = str(int(cursor) + 1)
            return 200, {}, response(note(following), cursor=following, more=following != "4")

        with serve(reply) as (origin, sent):
            self.configure(origin)
            value = self.collect()
            self.assertEqual(value["status"], "more")
            self.assertTrue(value["has_more"])
            self.assertEqual(self.saved()[:2], ("3", 1))
            self.assertEqual(len(sent), 2 + inbox.PAGE_LIMIT)
            self.assertEqual(self.collect()["pending_count"], 4)
            self.assertEqual(self.saved()[:2], ("4", 0))

    def test_error_after_page_and_a_later_process_resume_from_durable_cursor(self):
        broken = True

        def reply(params):
            cursor = params["arguments"].get("cursor")
            if cursor is None:
                return 200, {}, response(note("a1"), cursor="a1", more=True)
            if broken:
                return 503, {}, {"error": "identity_permission_unavailable"}
            return 200, {}, response(note("a2"), cursor="a2")

        with serve(reply) as (origin, sent):
            self.configure(origin)
            value = self.collect()
            self.assertEqual(value["status"], "remote_error")
            self.assertEqual(value["pending"], [])
            self.assertIsNone(value["pending_count"])
            self.assertEqual(self.saved()[:2], ("a1", 1))
            broken = False
            command = [sys.executable, str(inbox.__file__), "--repo", str(self.repo),
                       "--project", PROJECT, "--context", CONTEXT, "check"]
            process = subprocess.run(command, capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(process.stdout)["pending_count"], 2)
            self.assertEqual(sent[-1][2]["params"]["arguments"]["cursor"], "a1")

    def test_checkpoint_failure_rolls_back_entire_page(self):
        def reply(params):
            cursor = params["arguments"].get("cursor")
            following = "a1" if cursor is None else "a2"
            return 200, {}, response(note(following), cursor=following)

        with serve(reply) as (origin, _):
            self.configure(origin)
            self.assertEqual(self.collect()["status"], "ok")
            before = self.saved()
            with closing(sqlite3.connect(self.database())) as db:
                db.execute("""CREATE TRIGGER simulate_failed_checkpoint BEFORE UPDATE OF cursor
                    ON connection BEGIN SELECT RAISE(ABORT, 'fixture failure'); END""")
            self.assertEqual(self.collect()["status"], "local_error")
            self.assertEqual(self.saved(), before)
            with closing(sqlite3.connect(self.database())) as db:
                db.execute("DROP TRIGGER simulate_failed_checkpoint")
            self.assertEqual(self.collect()["pending_count"], 2)

    def test_unauthorized_or_invalid_cursor_withhold_saved_data(self):
        failure = None

        def reply(params):
            if isinstance(failure, int):
                return failure, {}, {"error": BODY}
            if failure:
                return 200, {}, response(error=failure)
            cursor = params["arguments"].get("cursor")
            return 200, {}, response(note("a1"), cursor="a1") if not cursor else response(cursor=cursor)

        with serve(reply) as (origin, _):
            self.configure(origin)
            self.assertEqual(self.collect()["pending_count"], 1)
            before = self.saved()
            for failure, status in ((401, "access_unavailable"), (403, "access_unavailable"),
                                    ("identity_forbidden", "access_unavailable"),
                                    ("annotation_cursor_invalid", "binding_changed")):
                with self.subTest(failure=failure):
                    value = self.collect()
                    self.assertEqual(value["status"], status)
                    self.assertEqual(value["pending"], [])
                    self.assertIsNone(value["pending_count"])
                    self.assertIsNone(value["has_more"])
                    self.assertNotIn(BODY, json.dumps(value))
                    self.assertEqual(self.saved(), before)
            self.assertEqual(inbox.local_action(self.repo, PROJECT, CONTEXT)["pending"], [])

    def test_origin_and_redirect_do_not_disclose_token(self):
        for invalid, fixture in (("http://example.test", True), ("http://localhost", True),
                                 ("http://127.0.0.1", False), ("https://name:pw@host", False),
                                 ("https://host/mcp/collaboration", False), ("https://host?", False),
                                 ("https://host\\@elsewhere", False), ("https://[::1]bad", False)):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(inbox.InboxError, "invalid_origin"):
                inbox.configure(self.repo, PROJECT, CONTEXT, invalid, WORKSPACE, fixture=fixture)
        with serve(lambda _: (200, {}, response())) as (destination, redirected):
            with serve(lambda _: (307, {"Location": destination + inbox.ENDPOINT}, None)) as (origin, sent):
                self.configure(origin)
                value = self.collect()
                self.assertEqual(value["status"], "remote_error")
                self.assertEqual(len(sent), 3)
                self.assertEqual(redirected, [])
                self.assertNotIn(TOKEN, json.dumps(value))
                self.assertEqual(self.saved(), (None, None, []))

    def test_does_not_persist_an_echoed_token_or_malformed_response(self):
        malformed = False

        def reply(_params):
            if malformed:
                return 200, {}, {"content": [{"type": "text", "text": "["}]}
            return 200, {}, response(note("a1", body=TOKEN), cursor="a1")

        with serve(reply) as (origin, _):
            self.configure(origin)
            for malformed in (False, True):
                value = self.collect()
                self.assertEqual(value["status"], "remote_error")
                self.assertEqual(self.saved(), (None, None, []))
                self.assertNotIn(TOKEN, json.dumps(value))
                self.assertNotIn(TOKEN.encode(), self.database().read_bytes())

    def test_independent_contexts_and_scope_binding(self):
        scope = PROJECT, WORKSPACE

        def reply(params):
            cursor = params["arguments"].get("cursor")
            project, workspace = scope
            entry = note("a2" if cursor else "a1", project=project, workspace=workspace)
            return 200, {}, response(entry, cursor=entry["id"])

        with serve(reply) as (origin, sent):
            self.assertEqual(self.collect()["status"], "unconfigured")
            self.assertEqual(self.collect("default")["status"], "invalid_context")
            self.assertEqual(sent, [])
            self.configure(origin)
            self.configure(origin, "context-2")
            self.collect()
            self.collect("context-2")
            self.assertNotIn("cursor", sent[-1][2]["params"]["arguments"])
            self.assertNotEqual(self.database(), self.database("context-2"))
            before = self.saved()
            with self.assertRaisesRegex(inbox.InboxError, "binding_changed"):
                self.configure(origin, workspace="workspace-changed")
            for scope in ((PROJECT, "workspace-changed"), ("project-changed", WORKSPACE)):
                value = self.collect()
                self.assertEqual(value["status"], "binding_changed")
                self.assertEqual(value["pending"], [])
                self.assertEqual(self.saved(), before)

    def test_credential_change_requires_explicit_replacement(self):
        def reply(params):
            cursor = params["arguments"].get("cursor")
            return 200, {}, response(note("a1"), cursor="a1") if not cursor else response(cursor=cursor)

        with serve(reply) as (origin, sent):
            self.configure(origin)
            self.assertEqual(self.collect()["status"], "ok")
            before = len(sent)
            with credential(""):
                self.assertEqual(self.collect()["status"], "credential_unavailable")
            with credential(NEW_TOKEN):
                self.assertEqual(self.collect()["status"], "credential_changed")
                self.assertEqual(len(sent), before)
                with self.assertRaisesRegex(inbox.InboxError, "credential_changed"):
                    self.configure(origin)
                self.configure(origin, replace=True)
                self.assertEqual(len(sent), before)
                self.assertEqual(self.collect()["pending_count"], 1)
                self.assertEqual(sent[-1][1]["Authorization"], f"Bearer {NEW_TOKEN}")
                self.assertEqual(sent[-1][2]["params"]["arguments"]["cursor"], "a1")
                self.assertNotIn(NEW_TOKEN.encode(), self.database().read_bytes())

    def test_refuses_tracked_or_unignored_storage(self):
        with serve(lambda _: (200, {}, response())) as (origin, sent):
            self.configure(origin)
            database = self.database()
            self.git("add", "-f", "--", str(database))
            self.assertEqual(self.collect()["status"], "local_error")
            self.assertEqual(sent, [])
            self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                     "-c", "core.hooksPath=.git/no-hooks", "commit", "-qm", "Tracked fixture")
            self.git("rm", "--cached", "-f", "--", str(database))
            self.assertEqual(self.collect()["status"], "local_error")
            self.assertEqual(sent, [])

    def test_refuses_storage_removed_from_git_ignore(self):
        with serve(lambda _: (200, {}, response())) as (origin, sent):
            self.configure(origin)
            (self.repo / ".gitignore").write_text("", encoding="utf-8")
            self.assertEqual(self.collect()["status"], "local_error")
            self.assertEqual(sent, [])

    def test_refuses_link_to_private_cache_outside_worktree(self):
        destination = Path(self.enterContext(tempfile.TemporaryDirectory()))
        try:
            (self.repo / ".local").symlink_to(destination, target_is_directory=True)
        except OSError:
            if os.name != "nt":
                self.skipTest("Directory symlinks unavailable on this host.")
            created = subprocess.run(
                ["cmd.exe", "/d", "/c", "mklink", "/J", str(self.repo / ".local"), str(destination)],
                capture_output=True,
            )
            if created.returncode:
                self.skipTest("Directory links unavailable on this host.")
        with serve(lambda _: (200, {}, response())) as (origin, sent):
            with self.assertRaisesRegex(inbox.InboxError, "local_error"):
                self.configure(origin)
            self.assertEqual(list(destination.iterdir()), [])
            self.assertEqual(sent, [])

    def test_time_budget_preserves_state_and_returns_promptly(self):
        def reply(_):
            time.sleep(2)
            return 200, {}, response(note("a1"), cursor="a1")

        with serve(reply) as (origin, _):
            self.configure(origin)
            with patch.object(inbox, "TIME_BUDGET", 0.3):
                start = time.monotonic()
                value = self.collect()
                elapsed = time.monotonic() - start
            self.assertLess(elapsed, 2)
            self.assertEqual(value["status"], "remote_error")
            self.assertEqual(self.saved(), (None, None, []))

    def test_concurrent_work_does_not_overwrite_checkpoint(self):
        requesting = threading.Event()
        release = threading.Event()

        def reply(_):
            requesting.set()
            release.wait(2)
            return 200, {}, response(note("a1"), cursor="a1")

        with serve(reply) as (origin, _):
            self.configure(origin)
            values = []
            worker = threading.Thread(target=lambda: values.append(self.collect()))
            worker.start()
            try:
                self.assertTrue(requesting.wait(2))
                self.assertEqual(self.collect()["status"], "busy")
            finally:
                release.set()
                worker.join()
            self.assertEqual(values[0]["status"], "ok")
            self.assertEqual(self.saved()[0], "a1")

    def test_project_check_entry_and_save_collect_and_gate_stays_offline(self):
        profile = "fixture.json"
        data = {
            profile: json.dumps({
                "schema": "team-project-check-profile/v1", "project_id": PROJECT,
                "entries": {"rules": "AGENTS.md", "readme": "README.md", "current": "CURRENT.md"},
            }),
            "AGENTS.md": "# Fixture rules\n",
            "README.md": "# Fixture\n[Current](CURRENT.md)\n",
            "CURRENT.md": f"# Current\nproject_id: {PROJECT}\nactive_task: Fixture\n",
            "notes.md": "# Fixture notes\n",
        }
        for name, content in data.items():
            (self.repo / name).write_text(content, encoding="utf-8")
        self.git("add", "--", ".gitignore", *data)
        self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                 "-c", "core.hooksPath=.git/no-hooks", "commit", "-qm", "Fixture")
        checker = Path(inbox.__file__).with_name("project_check.py")

        def check(command, *options):
            return subprocess.run([sys.executable, "-B", str(checker), command,
                                   "--repo", str(self.repo), "--profile", profile, *options],
                                  capture_output=True, text=True, encoding="utf-8")

        def reply(params):
            cursor = params["arguments"].get("cursor")
            return 200, {}, response(note("a1"), cursor="a1") if not cursor else response(cursor=cursor)

        opt_in = "--thoth-context", CONTEXT
        with serve(reply) as (origin, sent):
            self.configure(origin)
            implicit = check("enter", "--paths", "notes.md")
            self.assertEqual(implicit.returncode, 0, implicit.stdout + implicit.stderr)
            self.assertEqual(json.loads(implicit.stdout)["collaboration"]["thoth_updates"]["status"],
                             "not_requested")
            self.assertEqual(sent, [])
            for command, arguments in (("enter", ("--paths", "notes.md")),
                                       ("save", ("--paths", "notes.md", "--delivery", "worktree"))):
                outcome = check(command, *arguments, *opt_in)
                body = json.loads(outcome.stdout)
                self.assertEqual(outcome.returncode, 0, outcome.stdout + outcome.stderr)
                annotated = body["collaboration"]["thoth_updates"]
                self.assertEqual(annotated["status"], "ok")
                self.assertEqual([entry["id"] for entry in annotated["pending"]], ["a1"])
            self.assertEqual(sent[-1][2]["params"]["arguments"]["cursor"], "a1")
            self.assertEqual(len(sent), 6)
            self.assertEqual(check("gate", *opt_in).returncode, 2)
            check("gate")
            self.assertEqual(len(sent), 6)

    def test_session_inboxes_resume_and_resolve_independently(self):
        def reply(params):
            cursor = params["arguments"].get("cursor")
            if cursor == "a1":
                return 200, {}, response(note("a2"), cursor="a2")
            if cursor == "a2":
                return 200, {}, response(cursor=cursor)
            return 200, {}, response(note("a1"), cursor="a1")

        def event(session):
            return inbox.collect_session(self.repo, PROJECT, CONTEXT, session)

        with serve(reply) as (origin, sent):
            self.configure(origin)
            first = event("codex-session-one")
            second = event("codex-session-two")
            one, two = first["context_id"], second["context_id"]
            self.assertNotEqual(one, two)
            self.assertEqual(first["pending_count"], 1)
            self.assertEqual(second["pending_count"], 1)
            self.assertNotIn("cursor", sent[-1][2]["params"]["arguments"])
            self.assertEqual(inbox.local_action(self.repo, PROJECT, one, "a1", "Replied.")["status"],
                             "resolved")
            resumed = event("codex-session-one")
            self.assertEqual(resumed["context_id"], one)
            self.assertEqual(sent[-1][2]["params"]["arguments"]["cursor"], "a1")
            self.assertEqual([entry["id"] for entry in resumed["pending"]], ["a2"])
            self.assertEqual(self.saved(CONTEXT), (None, None, []))
            self.assertIsNone(self.saved(two)[2][0][2])
            self.assertNotIn(b"codex-session-one", self.database(one).read_bytes())
            self.assertEqual(self.collect(one)["pending_count"], 1)

    def test_missing_session_or_unapproved_template_does_not_start_receiving(self):
        with serve(lambda _: (200, {}, response())) as (origin, sent):
            self.configure(origin)
            for missing in (None, "", " ", "default", "all", "unknown", "/not-an-id"):
                value = inbox.collect_session(self.repo, PROJECT, CONTEXT, missing)
                self.assertEqual(value["status"], "invalid_session")
                self.assertIn("explicit", value["next_action"])
                self.assertNotIn("context_id", value)
            self.assertEqual(inbox.collect_session(self.repo, PROJECT, "missing", "event-1")["status"],
                             "unconfigured")
            with credential(NEW_TOKEN):
                value = inbox.collect_session(self.repo, PROJECT, CONTEXT, "event-1")
                self.assertEqual(value["status"], "credential_changed")
            self.assertEqual(list(self.database().parent.glob("*.sqlite3")), [self.database()])
            self.assertEqual(sent, [])

    def test_session_requires_current_template_and_never_rotates_implicitly(self):
        denied = False

        def reply(params):
            if denied:
                return 200, {}, response(error="identity_forbidden")
            cursor = params["arguments"].get("cursor")
            return 200, {}, response(note("a1"), cursor="a1") if not cursor else response(cursor=cursor)

        def event():
            return inbox.collect_session(self.repo, PROJECT, CONTEXT, "codex-session")

        with serve(reply) as (origin, sent), serve(reply) as (other_origin, redirected):
            self.configure(origin)
            received = event()
            derived = received["context_id"]
            self.assertEqual(received["pending_count"], 1)
            before = self.saved(derived)
            denied = True
            value = event()
            self.assertEqual(value["status"], "access_unavailable")
            self.assertEqual(value["pending"], [])
            self.assertEqual(self.saved(derived), before)
            denied = False
            requests = len(sent)
            with closing(sqlite3.connect(self.database())) as db, db:
                db.execute("UPDATE connection SET origin = ?", (other_origin,))
            self.assertEqual(event()["status"], "binding_changed")
            self.assertEqual(self.collect(derived)["status"], "binding_changed")
            self.assertEqual(len(sent), requests)
            self.assertEqual(redirected, [])
            with closing(sqlite3.connect(self.database())) as db, db:
                db.execute("UPDATE connection SET origin = ?", (origin,))
            with credential(NEW_TOKEN):
                self.configure(origin, replace=True)
                self.assertEqual(event()["status"], "credential_changed")
                self.assertEqual(self.collect(derived)["status"], "credential_changed")
                self.assertEqual(len(sent), requests)
                self.configure(origin, derived, replace=True)
                resumed = event()
                self.assertEqual(resumed["pending_count"], 1)
                self.assertEqual(sent[-1][2]["params"]["arguments"]["cursor"], "a1")
                self.assertEqual(sent[-1][1]["Authorization"], f"Bearer {NEW_TOKEN}")
                self.assertEqual(inbox.collect_session(self.repo, PROJECT, derived, "nested")["status"],
                                 "invalid_context")

    def test_pending_keeps_new_receipts_visible_and_offers_older_locations(self):
        denied = False

        def reply(params):
            if denied:
                return 403, {}, None
            cursor = params["arguments"].get("cursor")
            if cursor is None:
                return 200, {}, response(*(note(f"a{index}") for index in range(1, 51)),
                                         cursor="a50", more=True)
            if cursor == "a50":
                return 200, {}, response(note("a51"), cursor="a51")
            return 200, {}, response(cursor=cursor)

        with serve(reply) as (origin, _):
            self.configure(origin)
            newest = self.collect()
            self.assertEqual(newest["pending_count"], 51)
            self.assertEqual(newest["pending"][0]["id"], "a51")
            self.assertEqual(newest["pending_next_offset"], 50)
            older = inbox.collect(self.repo, PROJECT, CONTEXT, pending_offset=50)
            self.assertEqual([entry["id"] for entry in older["pending"]], ["a1"])
            self.assertNotIn("pending_next_offset", older)
            denied = True
            value = inbox.collect(self.repo, PROJECT, CONTEXT, pending_offset=50)
            self.assertEqual(value["status"], "access_unavailable")
            self.assertEqual(value["pending"], [])


if __name__ == "__main__":
    unittest.main()
