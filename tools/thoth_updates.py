"""Collect the existing Thoth annotation feed into an ignored, local inbox."""

import argparse
import hashlib
import http.client
import ipaddress
import json
import os
from pathlib import Path
import re
import socket
import sqlite3
import stat
import subprocess
import threading
import time
from contextlib import closing, contextmanager, nullcontext
from urllib.parse import urlsplit


LOCAL_DIR = ".local/thoth-updates"
ENDPOINT = "/mcp/collaboration"
PROTOCOL = "2025-03-26"
PAGE_LIMIT = 3
TIME_BUDGET = 8
MAX_RESPONSE = 2 * 1024 * 1024
PENDING_LIMIT = 50
TOKEN_PATTERN = re.compile(r"[A-Za-z0-9_-]{43}")
LOCAL_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,159}")
SESSION_CONTEXT = re.compile(r"session-[a-f0-9]{64}")
CONNECTION_SCOPE = ("project", "origin", "workspace", "fixture")
COMMIT = re.compile(r"[a-f0-9]{40}(?:[a-f0-9]{24})?")
LOCATOR_FIELDS = (
    "id", "snapshotId", "selection", "sourceId", "commit", "path",
    "startLine", "endLine", "jsonPointer", "contentHash",
)
SELECTION_FIELDS = {
    "repository_handoff": {"itemId", "handoffId"},
    "progress_report": {"itemId", "reportId"},
    "project": {"field"},
    "item": {"itemId", "field"},
    "backbone": set(),
    "structure_relation": {"relationId"},
    "portfolio_relation": {"relationId"},
    "relation": {"relationId"},
    "source": {"sourceId"},
    "statistic": {"metric"},
    "coverage": set(),
}
ANNOTATION_FIELDS = frozenset(LOCATOR_FIELDS) | {
    "projectId", "workspaceId", "surface", "startOffset", "endOffset", "quote",
    "body", "operationId", "actor", "authorLogin", "createdAt",
}
ACTIONS = {
    "ok": "Read each pending annotation and the current original source in Thoth before acting.",
    "more": "Repeat this check with the same project and context to continue.",
    "unconfigured": "Approve the origin and workspace locally with configure for this context.",
    "invalid_context": "Supply an explicit, stable context ID and project ID.",
    "invalid_session": "Run check with your explicit Thoth context. Automatic collection requires a valid Codex session ID.",
    "invalid_offset": "Use the pending_next_offset from the preceding check.",
    "invalid_origin": "Approve an HTTPS origin only. HTTP requires an explicit loopback fixture.",
    "credential_unavailable": "Privately supply a valid Thoth AI grant in THOTH_MCP_TOKEN.",
    "credential_changed": "Restore the configured grant or explicitly configure its replacement for this context.",
    "access_unavailable": "Restore this connection's Thoth access and retry the same context.",
    "binding_changed": "Verify the current Thoth project and workspace binding. Preserve this inbox for recovery.",
    "busy": "Retry this context after its other local operation finishes.",
    "local_error": "Check the local ignored inbox and retry after resolving the storage issue.",
    "remote_error": "Check the approved Thoth endpoint and connection, then retry the same context.",
    "local_only": "Run check to reverify access and read pending locations.",
    "resolved": "Continue from the original work item and its recorded reason.",
    "not_pending": "Use a pending annotation ID from a successful check in this context.",
    "invalid_reason": "Provide a concrete local reason without credentials.",
}


class InboxError(Exception):
    def __init__(self, status):
        super().__init__(status)
        self.status = status


INBOX_FAILURES = (InboxError, OSError, ValueError, sqlite3.Error, subprocess.SubprocessError,
                  RecursionError)


def require(condition, status="remote_error"):
    if not condition:
        raise InboxError(status)


def result(status, *, pending=None, pending_count=None, has_more=None):
    return {
        "status": status,
        "pending": [] if pending is None else pending,
        "pending_count": pending_count,
        "has_more": has_more,
        "next_action": ACTIONS[status],
    }


def origin_url(value, fixture=False):
    require(isinstance(value, str) and value.isascii() and not any(
        ord(char) <= 32 or ord(char) == 127 for char in value
    ), "invalid_origin")
    try:
        parsed = urlsplit(value)
        host, port = parsed.hostname, parsed.port
    except ValueError:
        raise InboxError("invalid_origin") from None
    require(host and not parsed.username and not parsed.password and "@" not in parsed.netloc
            and "%" not in parsed.netloc and parsed.path in ("", "/")
            and "?" not in value and "#" not in value, "invalid_origin")
    if parsed.scheme == "http":
        # Require a numeric loopback. A hostname can resolve differently after approval.
        try:
            loopback = ipaddress.ip_address(host).is_loopback
        except ValueError:
            loopback = False
        require(fixture and loopback, "invalid_origin")
    else:
        require(parsed.scheme == "https", "invalid_origin")
    require(re.fullmatch(r"[A-Za-z0-9.-]+|[a-fA-F0-9:]+", host)
            and (port is None or port > 0), "invalid_origin")
    authority = f"[{host}]" if ":" in host else host
    entered_authority = f"{authority}:{port}" if port is not None else authority
    require(parsed.netloc.lower() == entered_authority, "invalid_origin")
    if port is not None and port != {"http": 80, "https": 443}[parsed.scheme]:
        authority += f":{port}"
    return f"{parsed.scheme}://{authority}"


def private_token():
    token = os.environ.get("THOTH_MCP_TOKEN", "")
    require(TOKEN_PATTERN.fullmatch(token) is not None, "credential_unavailable")
    return token


def fingerprint(token):
    return hashlib.sha256(token.encode("ascii")).hexdigest()


def git(repo, *args):
    isolation = {"GIT_DIR", "GIT_COMMON_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
                 "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES",
                 "GIT_NAMESPACE", "THOTH_MCP_TOKEN"}
    env = {key: value for key, value in os.environ.items()
           if key.upper() not in isolation}
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, timeout=3, env=env,
    )


def check_local_path(path, *, directory=False):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return
    kind = stat.S_ISDIR if directory else stat.S_ISREG
    reparse = getattr(info, "st_file_attributes", 0) & getattr(
        stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0,
    )
    require(kind(info.st_mode) and not reparse, "local_error")
    if not directory:
        require(info.st_nlink == 1, "local_error")


def explicit_id(value):
    return (isinstance(value, str) and LOCAL_ID.fullmatch(value) is not None
            and value.lower() not in {"all", "default"})


def inbox_path(repo, project_id, context_id):
    require(isinstance(project_id, str) and LOCAL_ID.fullmatch(project_id) is not None
            and explicit_id(context_id), "invalid_context")
    repo = Path(repo).resolve(strict=True)
    top = git(repo, "rev-parse", "--show-toplevel")
    require(top.returncode == 0 and Path(top.stdout.decode("utf-8").rstrip("\r\n")).resolve() == repo,
            "local_error")
    for directory in (repo / ".local", repo / LOCAL_DIR):
        check_local_path(directory, directory=True)
    tracked = git(repo, "ls-files", "-z", "--", ":(icase).local")
    require(tracked.returncode == 0, "local_error")
    head = git(repo, "rev-parse", "--verify", "HEAD")
    tracked_files = tracked.stdout
    if head.returncode == 0:
        roots = git(repo, "ls-tree", "-z", "--name-only", "HEAD")
        require(roots.returncode == 0, "local_error")
        local_names = [name.decode("ascii") for name in roots.stdout.split(b"\0")
                       if name.lower() == b".local"]
        if local_names:
            committed = git(repo, "ls-tree", "-r", "-z", "--name-only", "HEAD", "--", *local_names)
            require(committed.returncode == 0, "local_error")
            tracked_files += committed.stdout
    require(not any(path.lower() == b".local" or path.lower() == LOCAL_DIR.encode("ascii")
                    or path.lower().startswith(LOCAL_DIR.encode("ascii") + b"/")
                    for path in tracked_files.split(b"\0")), "local_error")
    identity = hashlib.sha256(f"{project_id}\0{context_id}".encode("ascii")).hexdigest()
    name = f"{LOCAL_DIR}/{identity}.sqlite3"
    relatives = [name + suffix for suffix in ("", "-journal", "-wal", "-shm")]
    ignored = git(repo, "check-ignore", "--no-index", "--", *relatives)
    require(ignored.returncode == 0 and set(ignored.stdout.splitlines())
            == {path.encode("ascii") for path in relatives}, "local_error")
    for relative in relatives:
        check_local_path(repo / relative)
    return repo / name


@contextmanager
def transaction(db):
    db.execute("BEGIN IMMEDIATE")
    try:
        yield
        db.commit()
    except BaseException:
        db.rollback()
        raise


def open_inbox(path):
    db = sqlite3.connect(path, timeout=0, isolation_level=None)
    db.row_factory = sqlite3.Row
    return db


def load_config(db, project_id, context_id):
    config = db.execute("SELECT * FROM connection WHERE singleton = 1").fetchone()
    require(config is not None, "unconfigured")
    require(config["project"] == project_id and config["context"] == context_id, "binding_changed")
    require(config["origin"] == origin_url(config["origin"], config["fixture"] == 1),
            "invalid_origin")
    parent = template_context(config)
    if SESSION_CONTEXT.fullmatch(context_id):
        require(explicit_id(parent) and not SESSION_CONTEXT.fullmatch(parent), "binding_changed")
    else:
        require(parent is None, "binding_changed")
    return config


def template_context(config):
    return config["template_context"] if "template_context" in config.keys() else None


def connection_scope(config):
    return tuple(config[key] for key in CONNECTION_SCOPE)


@contextmanager
def approved_template(repo, project_id, context_id, credential):
    require(explicit_id(context_id) and not SESSION_CONTEXT.fullmatch(context_id),
            "invalid_context")
    path = inbox_path(repo, project_id, context_id)
    require(path.exists(), "unconfigured")
    with closing(open_inbox(path)) as db:
        # Keep the approval stable for the duration of a bounded session collection.
        db.execute("BEGIN")
        template = load_config(db, project_id, context_id)
        require(template["credential"] == credential, "credential_changed")
        yield template


def ensure_storage(repo, path, project_id, context_id):
    if not path.parent.exists():
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        path = inbox_path(repo, project_id, context_id)
    if not path.exists():
        try:
            descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError:
            check_local_path(path)
        else:
            os.close(descriptor)
    return path


def ensure_tables(db):
    db.execute("""CREATE TABLE IF NOT EXISTS connection (
        singleton INTEGER PRIMARY KEY CHECK (singleton = 1),
        project TEXT NOT NULL, context TEXT NOT NULL, origin TEXT NOT NULL,
        workspace TEXT NOT NULL, fixture INTEGER NOT NULL, credential TEXT NOT NULL,
        cursor TEXT, has_more INTEGER, template_context TEXT
    )""")
    db.execute("""CREATE TABLE IF NOT EXISTS annotations (
        id TEXT PRIMARY KEY, payload TEXT NOT NULL, resolution TEXT
    )""")


def verify_scope(config, template):
    require(template_context(config) == template["context"]
            and connection_scope(config) == connection_scope(template), "binding_changed")


def configure(repo, project_id, context_id, origin, workspace, *, fixture=False, replace=False):
    origin = origin_url(origin, fixture)
    require(fixture == origin.startswith("http://"), "invalid_origin")
    require(isinstance(workspace, str) and LOCAL_ID.fullmatch(workspace) is not None,
            "binding_changed")
    path = inbox_path(repo, project_id, context_id)
    token = private_token()
    require(not any(token in value for value in (project_id, context_id, origin, workspace)),
            "invalid_context")
    credential = fingerprint(token)
    scope = (project_id, origin, workspace, int(fixture))
    if SESSION_CONTEXT.fullmatch(context_id):
        require(path.exists(), "unconfigured")
        with closing(open_inbox(path)) as db:
            existing = load_config(db, project_id, context_id)
            approval = approved_template(repo, project_id, template_context(existing), credential)
            with approval as template, transaction(db):
                existing = load_config(db, project_id, context_id)
                verify_scope(existing, template)
                require(connection_scope(existing) == scope, "binding_changed")
                replace_credential(db, existing, credential, replace)
        return result("local_only")
    path = ensure_storage(repo, path, project_id, context_id)
    with closing(open_inbox(path)) as db, transaction(db):
        ensure_tables(db)
        existing = db.execute("SELECT * FROM connection WHERE singleton = 1").fetchone()
        if existing is None:
            db.execute("""INSERT INTO connection
                (singleton, project, context, origin, workspace, fixture, credential)
                VALUES (1, ?, ?, ?, ?, ?, ?)""",
                       (project_id, context_id, origin, workspace, int(fixture), credential))
        else:
            require(existing["context"] == context_id and template_context(existing) is None
                    and connection_scope(existing) == scope, "binding_changed")
            replace_credential(db, existing, credential, replace)
    return result("local_only")


def replace_credential(db, config, credential, replace):
    if config["credential"] != credential:
        require(replace, "credential_changed")
        db.execute("UPDATE connection SET credential = ? WHERE singleton = 1", (credential,))


def post(origin, token, message, deadline, *, notification=False, protocol=None):
    """Bound total elapsed network time, including DNS and a slowly streamed response."""
    remaining = deadline - time.monotonic()
    require(remaining > 0)
    target = urlsplit(origin)
    connection_type = http.client.HTTPSConnection if target.scheme == "https" else http.client.HTTPConnection
    connection = connection_type(target.hostname, port=target.port, timeout=remaining)
    headers = {
        "Authorization": "Bearer " + token,
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    }
    if protocol:
        headers["MCP-Protocol-Version"] = protocol
    outcome = []
    sockets = []

    def request():
        try:
            connection.connect()
            sockets.append(connection.sock)
            require(time.monotonic() < deadline)
            connection.request("POST", ENDPOINT, json.dumps(message), headers)
            with connection.getresponse() as response:
                if response.status in (401, 403):
                    raise InboxError("access_unavailable")
                require(response.status == (202 if notification else 200))
                if notification:
                    outcome.append(None)
                else:
                    require(response.headers.get_content_type() == "application/json")
                    body = response.read(MAX_RESPONSE + 1)
                    require(len(body) <= MAX_RESPONSE and token.encode("ascii") not in body)
                    outcome.append(json.loads(body))
        except InboxError as error:
            outcome.append(error)
        except (OSError, ValueError, http.client.HTTPException, RecursionError):
            outcome.append(InboxError("remote_error"))
        finally:
            connection.close()

    worker = threading.Thread(target=request, daemon=True)
    worker.start()
    worker.join(max(0, deadline - time.monotonic()))
    if worker.is_alive():
        for sock in sockets:
            if sock is not None:
                try:
                    sock.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass
        raise InboxError("remote_error")
    require(len(outcome) == 1)
    if isinstance(outcome[0], InboxError):
        raise outcome[0]
    return outcome[0]


def rpc(origin, token, method, params, deadline, *, protocol=None):
    message = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    response = post(origin, token, message, deadline, protocol=protocol)
    require(isinstance(response, dict) and response.get("jsonrpc") == "2.0"
            and type(response.get("id")) is int and response["id"] == 1
            and "error" not in response and isinstance(response.get("result"), dict))
    return response["result"]


def initialize(origin, token, deadline):
    answered = rpc(origin, token, "initialize", {
        "protocolVersion": PROTOCOL,
        "capabilities": {},
        "clientInfo": {"name": "teambuddy-thoth-updates", "version": "1"},
    }, deadline)
    protocol = answered.get("protocolVersion")
    require(protocol in (PROTOCOL, "2025-06-18", "2025-11-25"))
    post(origin, token, {"jsonrpc": "2.0", "method": "notifications/initialized"},
         deadline, notification=True, protocol=protocol)
    return protocol


def tool_payload(result_value):
    require(type(result_value.get("isError", False)) is bool)
    payload = result_value.get("structuredContent")
    if payload is None:
        content = result_value.get("content")
        require(isinstance(content, list) and len(content) == 1 and isinstance(content[0], dict)
                and content[0].get("type") == "text" and isinstance(content[0].get("text"), str))
        try:
            payload = json.loads(content[0]["text"])
        except (ValueError, RecursionError):
            raise InboxError("remote_error") from None
    require(isinstance(payload, dict))
    if result_value.get("isError"):
        code = payload.get("code")
        if code == "annotation_cursor_invalid":
            raise InboxError("binding_changed")
        if code in ("identity_unauthorized", "identity_forbidden",
                    "identity_permission_unavailable", "identity_project_permission_unavailable"):
            raise InboxError("access_unavailable")
        raise InboxError("remote_error")
    return payload


def reference(value):
    return isinstance(value, str) and len(value) in range(1, 161) and all(
        ord(character) >= 32 and ord(character) != 127 for character in value
    )


def valid_locator(entry):
    selection = entry.get("selection")
    kind = selection.get("kind") if isinstance(selection, dict) else None
    fields = SELECTION_FIELDS.get(kind) if isinstance(kind, str) else None
    return (
        all(reference(entry.get(key)) for key in ("id", "snapshotId", "sourceId"))
        and isinstance(entry.get("commit"), str) and COMMIT.fullmatch(entry["commit"])
        and isinstance(entry.get("path"), str) and 0 < len(entry["path"]) <= 4096
        and not any(ord(char) < 32 or ord(char) == 127 for char in entry["path"])
        and fields is not None and selection.keys() == fields | {"kind"}
        and all(reference(selection[field]) for field in fields)
        and all(entry.get(key) is None or
                (type(entry[key]) is int and entry[key] > 0) for key in ("startLine", "endLine"))
        and ("jsonPointer" not in entry or
             (isinstance(entry["jsonPointer"], str) and len(entry["jsonPointer"]) <= 2000))
        and (entry.get("contentHash") is None or
             (isinstance(entry["contentHash"], str) and len(entry["contentHash"]) <= 160))
    )


def page(origin, token, config, cursor, deadline, protocol):
    arguments = {"projectId": config["project"], "workspaceId": config["workspace"]}
    if cursor is not None:
        arguments["cursor"] = cursor
    payload = tool_payload(rpc(origin, token, "tools/call", {
        "name": "collaboration_annotation_updates", "arguments": arguments,
    }, deadline, protocol=protocol))
    require(token not in json.dumps(payload, ensure_ascii=False))
    annotations = payload.get("annotations")
    checkpoint = payload.get("checkpointCursor")
    more = payload.get("hasMore")
    require(isinstance(annotations, list) and len(annotations) <= 50
            and "checkpointCursor" in payload and (checkpoint is None or reference(checkpoint))
            and type(more) is bool)
    receipts = []
    for entry in annotations:
        require(isinstance(entry, dict))
        require(entry.get("projectId") == config["project"]
                and entry.get("workspaceId") == config["workspace"], "binding_changed")
        require(valid_locator(entry)
                and all(isinstance(entry.get(key), str) and entry[key].strip()
                        for key in ("body", "quote")))
        receipt = {key: value for key, value in entry.items() if key in ANNOTATION_FIELDS}
        receipts.append((receipt["id"], json.dumps(receipt, ensure_ascii=True, sort_keys=True)))
    require(checkpoint == (receipts[-1][0] if receipts else cursor)
            and (not receipts or checkpoint != cursor) and (not more or bool(receipts)))
    return receipts, checkpoint, more


def collect(repo: Path, project_id: str, context_id: str, *, pending_offset: int = 0) -> dict:
    """Collect bounded pages and return source locators only after reauthorizing."""
    try:
        require(type(pending_offset) is int and 0 <= pending_offset <= 2**63 - 1,
                "invalid_offset")
        path = inbox_path(repo, project_id, context_id)
        require(path.exists(), "unconfigured")
        token = private_token()
        with closing(open_inbox(path)) as db:
            config = load_config(db, project_id, context_id)
            parent = template_context(config)
            approval = (approved_template(repo, project_id, parent, fingerprint(token))
                        if parent is not None else nullcontext())
            with approval as template:
                return collect_pages(db, project_id, context_id, token, template, pending_offset)
    except INBOX_FAILURES as error:
        return failed(error)


def collect_session(repo: Path, project_id: str, configured_context: str, session_id: str) -> dict:
    """Use the approved local connection with a separate durable cursor for this Codex session."""
    context_id = None
    try:
        require(explicit_id(session_id) and session_id.lower() not in {"unknown", "null", "none"},
                "invalid_session")
        require(isinstance(project_id, str) and LOCAL_ID.fullmatch(project_id) is not None
                and explicit_id(configured_context)
                and not SESSION_CONTEXT.fullmatch(configured_context), "invalid_context")
        identity = f"{project_id}\0{configured_context}\0{session_id}".encode("ascii")
        context_id = "session-" + hashlib.sha256(identity).hexdigest()
        token = private_token()
        credential = fingerprint(token)
        with approved_template(repo, project_id, configured_context, credential) as template:
            path = inbox_path(repo, project_id, context_id)
            path = ensure_storage(repo, path, project_id, context_id)
            with closing(open_inbox(path)) as db:
                with transaction(db):
                    ensure_tables(db)
                    db.execute("""INSERT OR IGNORE INTO connection
                        (singleton, project, context, origin, workspace, fixture, credential,
                         template_context) VALUES (1, ?, ?, ?, ?, ?, ?, ?)""",
                               (project_id, context_id, template["origin"], template["workspace"],
                                template["fixture"], credential, configured_context))
                value = collect_pages(db, project_id, context_id, token, template)
    except INBOX_FAILURES as error:
        value = failed(error)
    if context_id is not None:
        value["context_id"] = context_id
    return value


def collect_pages(db, project_id, context_id, token, template, pending_offset=0):
    credential = fingerprint(token)
    deadline = time.monotonic() + TIME_BUDGET
    protocol = None
    seen_cursors = set()
    for _ in range(PAGE_LIMIT):
        with transaction(db):
            config = load_config(db, project_id, context_id)
            verify_collection(config, credential, template)
            origin, cursor = config["origin"], config["cursor"]
            if protocol is None:
                protocol = initialize(origin, token, deadline)
            receipts, checkpoint, more = page(origin, token, config, cursor, deadline, protocol)
            # Refuse a non-progressing sequence without replacing a good saved checkpoint.
            seen_cursors.add(cursor)
            require(not receipts or checkpoint not in seen_cursors)
            db.executemany("INSERT OR IGNORE INTO annotations (id, payload) VALUES (?, ?)",
                           receipts)
            db.execute("UPDATE connection SET cursor = ?, has_more = ? WHERE singleton = 1",
                       (checkpoint, more))
        if not more or time.monotonic() >= deadline:
            break
    with transaction(db):
        current = load_config(db, project_id, context_id)
        verify_collection(current, credential, template)
        count = db.execute("SELECT COUNT(*) FROM annotations WHERE resolution IS NULL").fetchone()[0]
        rows = db.execute("""SELECT payload FROM annotations
            WHERE resolution IS NULL ORDER BY rowid DESC LIMIT ? OFFSET ?""",
                          (PENDING_LIMIT, pending_offset))
        locators = []
        for row in rows:
            data = json.loads(row["payload"])
            locators.append({key: data[key] for key in LOCATOR_FIELDS if key in data})
        more = bool(current["has_more"])
    value = result("more" if more else "ok", pending=locators, pending_count=count, has_more=more)
    next_offset = pending_offset + len(locators)
    if next_offset < count:
        value["pending_next_offset"] = next_offset
    return value


def verify_collection(config, credential, template):
    if template is not None:
        verify_scope(config, template)
    require(config["credential"] == credential, "credential_changed")


def failed(error):
    if isinstance(error, InboxError):
        return result(error.status)
    if isinstance(error, sqlite3.OperationalError) and (
        getattr(error, "sqlite_errorcode", None) in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED)
    ):
        return result("busy")
    return result("local_error")


def local_action(repo, project_id, context_id, annotation=None, reason=None):
    path = inbox_path(repo, project_id, context_id)
    require(path.exists(), "unconfigured")
    with closing(open_inbox(path)) as db, transaction(db):
        config = load_config(db, project_id, context_id)
        if annotation is None:
            return result("local_only")
        token = os.environ.get("THOTH_MCP_TOKEN")
        require(reference(annotation) and isinstance(reason, str)
                and 0 < len(reason.strip()) <= 4000 and (not token or token not in reason),
                "invalid_reason")
        require(all(fingerprint(candidate) != config["credential"]
                    for candidate in TOKEN_PATTERN.findall(reason)), "invalid_reason")
        updated = db.execute("""UPDATE annotations SET resolution = ?
            WHERE id = ? AND resolution IS NULL""", (reason.strip(), annotation))
        require(updated.rowcount == 1, "not_pending")
    return result("resolved")


class QuietParser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(2, "Invalid arguments. Run with --help for usage.\n")


def main():
    parser = QuietParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--project", required=True)
    parser.add_argument("--context", required=True)
    commands = parser.add_subparsers(dest="command", required=True)
    setup = commands.add_parser("configure")
    setup.add_argument("--origin", required=True)
    setup.add_argument("--workspace", required=True)
    setup.add_argument("--loopback-fixture", action="store_true")
    setup.add_argument("--replace-credential", action="store_true")
    check = commands.add_parser("check")
    check.add_argument("--pending-offset", type=int, default=0)
    commands.add_parser("status")
    resolve = commands.add_parser("resolve")
    resolve.add_argument("--annotation", required=True)
    resolve.add_argument("--reason", required=True)
    args = parser.parse_args()
    scope = (args.repo, args.project, args.context)
    try:
        if args.command == "configure":
            value = configure(*scope, args.origin, args.workspace,
                              fixture=args.loopback_fixture, replace=args.replace_credential)
        elif args.command == "check":
            value = collect(*scope, pending_offset=args.pending_offset)
        elif args.command == "resolve":
            value = local_action(*scope, args.annotation, args.reason)
        else:
            value = local_action(*scope)
    except INBOX_FAILURES as error:
        value = failed(error)
    print(json.dumps(value))
    return 0 if value["status"] in {"ok", "more", "local_only", "resolved"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
