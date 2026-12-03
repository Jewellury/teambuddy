#!/usr/bin/env python3
"""Bounded project entry, derived-context repair and delivery checks. Python 3.10+."""
from __future__ import annotations

import argparse
from contextlib import contextmanager
from functools import lru_cache
import hashlib
from html.parser import HTMLParser
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import stat
import subprocess
import sys
import tempfile
from types import SimpleNamespace
from urllib.parse import unquote, urlsplit

# Installed method packages are immutable, including their file set.
sys.dont_write_bytecode = True
OWNER = "teambuddy-project-check"
MAX_TEXT = 8 * 1024 * 1024
MAX_FILES = 100000


@lru_cache(maxsize=1)
def backbone_tool():
    spec = spec_from_file_location("backbone_review", Path(__file__).with_name("backbone_review.py"))
    tool = module_from_spec(spec)
    spec.loader.exec_module(tool)
    return tool


def backbone_api():
    return SimpleNamespace(need=need, CheckError=CheckError, relative=relative, safe=safe,
                           read_bytes=read_bytes, blob=blob, digest=digest, encoded=encoded)


class CheckError(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def need(condition, code, message):
    if not condition:
        raise CheckError(code, message)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(value):
    return digest(encoded(value))


def linked(path):
    info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info, "st_file_attributes", 0) & 0x400)


def checked_absolute(value):
    path = Path(os.path.abspath(value))
    for part in reversed((path, *path.parents)):
        if os.path.lexists(part):
            need(not linked(part), "unsafe_path", "Refusing symlink/junction: " + str(part))
    return path


def relative(name):
    need(isinstance(name, str) and bool(name), "unsafe_path", "Expected repository-relative path")
    need(not re.search(r"[\\:\x00-\x1f]", name) and not name.startswith("/"),
         "unsafe_path", "Expected POSIX relative path: " + name)
    need(all(p not in ("", ".", "..") and p.lower() != ".git" for p in name.split("/")),
         "unsafe_path", "Path escapes or addresses Git metadata: " + name)
    return str(PurePosixPath(name))


def safe(root, name):
    return checked_absolute(root / relative(name))


def read_bytes(root, name):
    path = safe(root, name)
    need(path.is_file(), "missing_file", "Missing regular file: " + name)
    need(path.stat().st_size <= MAX_TEXT, "size_limit", "Text input exceeds 8 MiB: " + name)
    return path.read_bytes()


def read_json(root, name):
    try:
        value = json.loads(read_bytes(root, name).decode("utf-8-sig"))
    except (ValueError, UnicodeDecodeError) as exc:
        raise CheckError("invalid_json", "Invalid JSON: " + name) from exc
    need(isinstance(value, dict), "invalid_json", "Expected JSON object: " + name)
    return value


def subprocess_environment():
    env = {key: value for key, value in os.environ.items() if key.upper() != "THOTH_MCP_TOKEN"}
    env.update(GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1")
    return env


def git(root, *args, allow_failure=False):
    # No project-provided commands, filters, hooks, shell, fetch or remote operations.
    result = subprocess.run(["git", "-c", "core.fsmonitor=false", "-C", str(root), *args],
                            capture_output=True, check=False, env=subprocess_environment())
    if result.returncode and not allow_failure:
        raise CheckError("git_error", result.stderr.decode("utf-8", "replace").strip())
    return result


def repository(value):
    root = checked_absolute(value)
    actual = git(root, "rev-parse", "--show-toplevel").stdout.decode("utf-8").strip()
    need(os.path.normcase(str(root)) == os.path.normcase(str(checked_absolute(actual))),
         "repo_root", "--repo must be the actual Git checkout root")
    return root


def load_profile(root, name):
    name = relative(name)
    return validate_profile(name, read_json(root, name))


def validate_profile(name, profile):
    need(isinstance(profile, dict), "profile_schema", "Expected a project-check profile object")
    need(profile.get("schema") == "team-project-check-profile/v1", "profile_schema", "Unknown profile schema")
    allowed = {"schema", "project_id", "entries", "related_paths", "methods", "current_history_marker", "writer_checks", "backbone_review"}
    need(not set(profile) - allowed, "profile_fields", "Unsupported profile fields; executable configuration is not allowed")
    need(isinstance(profile.get("project_id"), str) and bool(profile["project_id"].strip()),
         "project_id", "Profile requires the existing project_id; uppercase IDs are accepted")
    entries = profile.get("entries")
    need(isinstance(entries, dict) and all(k in entries for k in ("rules", "readme", "current")),
         "profile_entries", "entries requires rules, readme and current")
    for value in entries.values():
        relative(value)
    related = profile.get("related_paths", [])
    need(isinstance(related, list), "profile_paths", "related_paths must be an array")
    for value in related:
        relative(value)
    methods = profile.get("methods")
    if methods is not None:
        need(isinstance(methods, dict) and set(methods) == {"adoption", "expected_version"},
             "profile_methods", "methods requires adoption and expected_version")
        relative(methods["adoption"])
        need(isinstance(methods["expected_version"], str) and bool(re.fullmatch(r"\d+\.\d+\.\d+(?:-[a-z0-9.-]+)?", methods["expected_version"])),
             "profile_methods", "Invalid expected_version")
    writers = profile.get("writer_checks", {})
    need(isinstance(writers, dict) and not set(writers) - {"locks", "journals"}, "profile_writers", "Unknown writer checks")
    for values in writers.values():
        need(isinstance(values, list), "profile_writers", "Writer checks must be arrays")
        for value in values:
            relative(value)
    if "current_history_marker" in profile:
        need(isinstance(profile["current_history_marker"], str) and bool(profile["current_history_marker"].strip()),
             "profile_history", "History marker must be nonempty text")
    if "backbone_review" in profile:
        configured = backbone_tool().config(profile, backbone_api())
        need(configured["record"].casefold() != name.casefold() and configured["structure"].casefold() != name.casefold(),
             "backbone_profile", "Review paths must not replace their profile")
    return profile


def index_tree(root):
    result = {}
    for row in git(root, "ls-files", "--stage", "-z").stdout.split(b"\0"):
        if not row:
            continue
        meta, raw_name = row.split(b"\t", 1)
        mode, oid, stage = meta.decode("ascii").split()
        name = raw_name.decode("utf-8")
        result[name] = {"mode": mode, "oid": oid, "stage": stage}
    return result


def commit_tree(root, commit):
    need(bool(re.fullmatch(r"[0-9a-fA-F]{40,64}", commit or "")), "commit_id", "--commit requires a full commit SHA")
    resolved = git(root, "rev-parse", "--verify", commit + "^{commit}").stdout.decode().strip()
    result = {}
    for row in git(root, "ls-tree", "-r", "-z", "--full-tree", resolved).stdout.split(b"\0"):
        if not row:
            continue
        meta, raw_name = row.split(b"\t", 1)
        mode, kind, oid = meta.decode().split()
        result[raw_name.decode("utf-8")] = {"mode": mode, "oid": oid, "stage": "0"}
    return resolved, result


def snapshot(root, content_paths=()):
    head_result = git(root, "rev-parse", "--verify", "HEAD", allow_failure=True)
    head = head_result.stdout.decode().strip() if not head_result.returncode else None
    index = index_tree(root)
    names = set(index)
    names.update(p.decode("utf-8") for p in git(root, "ls-files", "--others", "--exclude-standard", "-z").stdout.split(b"\0") if p)
    content_paths = set(content_paths)
    names.update(content_paths)
    need(len(names) <= MAX_FILES, "scan_limit", "Checkout exceeds bounded 100000-file scan")
    files = {}
    for name in sorted(names):
        try:
            path = safe(root, name)
            if not path.exists():
                files[name] = {"kind": "missing"}
            elif path.is_file():
                info = path.lstat()
                files[name] = {"kind": "file", "metadata": {"size": info.st_size, "mtime_ns": info.st_mtime_ns,
                                                           "ctime_ns": info.st_ctime_ns, "mode": info.st_mode}}
                if name in content_paths:
                    h = hashlib.sha256()
                    with path.open("rb") as source:
                        for block in iter(lambda: source.read(1024 * 1024), b""):
                            h.update(block)
                    files[name]["sha256"] = h.hexdigest()
            else:
                files[name] = {"kind": "non_file"}
        except CheckError as exc:
            files[name] = {"kind": "unread", "reason": exc.code}
    return {"head": head, "files": files, "index": index}


def blob(root, item):
    need(item["stage"] == "0" and item["mode"] in ("100644", "100755"),
         "unsupported_object", "Unmerged, symlink or non-regular Git object is not followed")
    size = int(git(root, "cat-file", "-s", item["oid"]).stdout)
    need(size <= MAX_TEXT, "size_limit", "Git text input exceeds 8 MiB")
    return git(root, "cat-file", "blob", item["oid"]).stdout


def text_normalization_allowed(root, name, source="index"):
    args = ["check-attr", "-z"]
    args += ["--cached"] if source == "index" else ["--source", source]
    args += ["text", "eol", "filter", "working-tree-encoding", "--", name]
    result = git(root, *args, allow_failure=True)
    if result.returncode:
        return False  # Older Git without --source: strict bytes, never a false pass.
    fields = result.stdout.decode("utf-8").split("\0")
    attrs = {fields[i + 1]: fields[i + 2] for i in range(0, len(fields) - 1, 3)}
    if attrs.get("text") == "unset":
        return False
    if any(attrs.get(key) not in ("unspecified", "unset") for key in ("filter", "working-tree-encoding")):
        return False
    if attrs.get("text") in ("set", "auto") or attrs.get("eol") in ("lf", "crlf"):
        return True
    autocrlf = git(root, "config", "--get", "core.autocrlf", allow_failure=True).stdout.decode().strip().lower()
    return attrs.get("text") == "unspecified" and autocrlf in ("true", "input")


def same_content(a, b, root=None, name=None, source="index"):
    if a == b:
        return True
    # Git may normalize text line endings; no clean/smudge filter is executed.
    try:
        a.decode("utf-8"); b.decode("utf-8")
    except UnicodeDecodeError:
        return False
    return (b"\0" not in a + b and a.replace(b"\r\n", b"\n") == b.replace(b"\r\n", b"\n")
            and root is not None and text_normalization_allowed(root, name, source))


def local_links(text, html_only=False):
    if html_only:
        class References(HTMLParser):
            def __init__(self):
                super().__init__(convert_charrefs=True)
                self.targets = []
            def handle_starttag(self, tag, attrs):
                self.targets.extend(value for key, value in attrs if key in ("href", "src") and value)
        parser = References()
        parser.feed(text)
        yield from parser.targets
        return
    # Bounded syntax: inline Markdown, reference definitions and HTML href/src.
    text = re.sub(r"```.*?```|~~~.*?~~~", "", text, flags=re.S)
    patterns = [r"\]\((<[^>]+>|[^\s)]+)(?:\s+[^)]*)?\)",
                r"^\s*\[[^\]]+\]:\s*(<[^>]+>|\S+)", r"(?:href|src)\s*=\s*[\"']([^\"']+)[\"']"]
    for pattern in patterns:
        for match in re.finditer(pattern, text, re.M | re.I):
            yield match.group(1).strip("<>")


def link_target(source, link):
    parts = urlsplit(link)
    if parts.scheme or parts.netloc:
        need(parts.scheme.lower() in ("http", "https", "mailto", "tel") or bool(parts.netloc),
             "nonportable_link", "Unsupported external URI: " + link)
        return None
    if not parts.path:
        return None
    decoded = unquote(parts.path)
    need(not decoded.startswith("/"), "unsafe_path", "Absolute local link: " + link)
    return relative(posixpath.normpath(posixpath.join(posixpath.dirname(source), decoded)))


def issue(report, code, source, message, severity="error"):
    item = {"code": code, "source": source, "message": message, "severity": severity}
    if item not in report["issues"]:
        report["issues"].append(item)


def base_report(command, root, profile_name, profile):
    return {"schema": "team-project-check-result/v1", "command": command, "repo": str(root),
            "profile": profile_name, "project_id": profile["project_id"], "issues": [], "context": [],
            "coverage": {"structure": "not_checked", "semantics": "unknown", "writers": "unknown",
                         "delivery": "not_checked", "shared_acceptance": "unknown"},
            "unknown": ["CURRENT is an entry declaration, not a verified goal or decision.",
                        "Snapshots and absence of locks do not prove absence of other writers.",
                        "Outside the declared content scope, only Git object IDs and lstat metadata are observed; content consistency is unknown.",
                        "No remote sharing, human acceptance, model capability or business tests were verified.",
                        "Link checks cover direct local file targets, not fragments, remote URLs or all Markdown dialects."]}


def writer_checks(root, profile, report):
    checks = {"locks": [".local/method-install.lock"], "journals": [".team-governance/install-journal.json"]}
    for kind, names in profile.get("writer_checks", {}).items():
        checks[kind] += names
    for kind, names in checks.items():
        for name in sorted(set(names)):
            try:
                if safe(root, name).exists():
                    issue(report, "writer_" + kind, name, "Existing writer/recovery evidence; preserve and coordinate with its owner")
            except CheckError as exc:
                issue(report, exc.code, name, str(exc))
    report["coverage"]["writers"] = "signals_checked_not_exclusivity"


def methods_check(root, profile, report, reader, tree=None):
    config = profile.get("methods")
    if not config:
        report["coverage"]["methods"] = "unknown_not_configured"
        report["unknown"].append("Method adoption/version was not configured.")
        return []
    name = config["adoption"]
    dependencies = [name]
    try:
        adoption = json.loads(reader(name).decode("utf-8-sig"))
        need(adoption.get("schema") == "team-method-adoption/v1", "method_schema", "Unknown adoption schema")
        version = adoption.get("version")
        need(version == config["expected_version"], "method_version", "Installed version differs from expected_version")
        prefix = ".team-governance/versions/" + version + "/"
        manifest_name = prefix + "release.json"
        dependencies.append(manifest_name)
        manifest_bytes = reader(manifest_name)
        need(digest(manifest_bytes) == adoption.get("source_package_sha256"), "method_manifest", "Adoption manifest hash mismatch")
        manifest = json.loads(manifest_bytes.decode("utf-8-sig"))
        need(manifest.get("schema") == "team-method-release/v1" and manifest.get("version") == version,
             "method_manifest", "Release identity mismatch")
        need(isinstance(manifest.get("files"), dict) and isinstance(adoption.get("entry_hashes"), dict),
             "method_manifest", "Missing file hashes")
        need("VERSION" in manifest["files"] and reader(prefix + "VERSION").decode("utf-8").strip() == version,
             "method_version", "Installed VERSION differs from the release identity")
        declared_skills = sorted(PurePosixPath(p).parts[1] for p in manifest["files"]
                                 if re.fullmatch(r"skills/[^/]+/SKILL.md", p))
        need(isinstance(manifest.get("skills"), list) and declared_skills == sorted(manifest["skills"]) and len(declared_skills) == 10,
             "method_manifest", "Expected the ten declared method skills")
        if tree is None:
            actual_files = set()
            pending = [safe(root, prefix.rstrip("/"))]
            while pending:
                folder = pending.pop()
                for candidate in folder.iterdir():
                    rel = candidate.relative_to(root).as_posix()
                    checked = safe(root, rel)
                    if checked.is_dir():
                        pending.append(checked)
                    else:
                        need(checked.is_file(), "method_manifest", "Non-regular package item: " + rel)
                        actual_files.add(rel[len(prefix):])
                need(len(actual_files) + len(pending) < MAX_FILES, "scan_limit", "Package exceeds scan limit")
        else:
            actual_files = {p[len(prefix):] for p in tree if p.startswith(prefix)}
        need(actual_files == set(manifest["files"]) | {"release.json"},
             "method_manifest", "Installed package has missing or unexpected files")
        for rel, sha in manifest["files"].items():
            target = prefix + relative(rel)
            dependencies.append(target)
            need(digest(reader(target)) == sha, "method_hash", "Installed method file differs: " + target)
        for target, sha in adoption["entry_hashes"].items():
            relative(target)
            dependencies.append(target)
            need(digest(reader(target)) == sha, "method_entry", "Discovery entry differs: " + target)
        report["method_version"] = version
        report["method_manifest_sha256"] = digest(manifest_bytes)
        report["coverage"]["methods"] = "declared_package_and_entries_verified"
        report["unknown"].append("Package hashes establish integrity against adoption metadata, not publisher authenticity or client discovery.")
    except (CheckError, ValueError, KeyError, TypeError) as exc:
        issue(report, getattr(exc, "code", "method_format"), name, str(exc))
        report["coverage"]["methods"] = "failed"
    return dependencies


def inspect(root, profile_name, profile, report, extra=(), tree=None):
    def reader(name):
        relative(name)
        if tree is None:
            return read_bytes(root, name)
        need(name in tree, "delivery_missing", "Missing from actual delivery object: " + name)
        return blob(root, tree[name])

    required = set([profile_name, *profile["entries"].values(), *profile.get("related_paths", [])])
    names = sorted(required | set(extra))
    dependencies = set(names)
    checked = 0
    for name in names:
        try:
            if name not in required and (name not in tree if tree is not None else not safe(root, name).exists()):
                continue  # Explicitly scoped deletion; remaining links still have to resolve.
            data = reader(name)
            checked += 1
            if Path(name).suffix.lower() not in (".md", ".html", ".htm"):
                continue
            text = data.decode("utf-8-sig")
            for link in local_links(text, html_only=Path(name).suffix.lower() in (".html", ".htm")):
                try:
                    target = link_target(name, link)
                    if target is None:
                        continue
                    dependencies.add(target)
                    if tree is None:
                        need(safe(root, target).exists(), "broken_link", "Missing local target: " + link)
                    else:
                        exists = target in tree or any(p.startswith(target + "/") for p in tree)
                        need(exists, "delivery_missing", "Link target absent from delivery: " + link)
                        if target in tree:
                            need(tree[target]["mode"] in ("100644", "100755") and tree[target]["stage"] == "0",
                                 "unsupported_object", "Link targets symlink/unmerged/non-regular object: " + target)
                except (CheckError, ValueError) as exc:
                    issue(report, getattr(exc, "code", "invalid_link"), name, str(exc))
            if name == profile["entries"]["current"]:
                context_from_current(profile, name, text, report)
        except (CheckError, UnicodeDecodeError) as exc:
            issue(report, getattr(exc, "code", "text_encoding"), name, str(exc))
    method_dependencies = methods_check(root, profile, report, reader, tree)
    dependencies.update(method_dependencies)
    report["method_dependencies"] = method_dependencies
    report["coverage"]["structure"] = {"files_checked": checked, "requested": len(names), "link_depth": 1}
    report["dependencies"] = sorted(dependencies)


def context_from_current(profile, name, text, report):
    marker = profile.get("current_history_marker")
    lines = text.splitlines()
    boundary = next((i for i, line in enumerate(lines) if marker and marker in line), len(lines))
    if marker and boundary == len(lines):
        issue(report, "history_marker_missing", name, "Configured history marker was not found", "warning")
    fields = []
    for number, line in enumerate(lines[:boundary], 1):
        if re.match(r"^[A-Za-z_][\w-]*:\s*\S", line):
            fields.append({"source": name + ":" + str(number), "declaration": line})
    ids = [item["declaration"].split(":", 1)[1].strip() for item in fields if item["declaration"].startswith("project_id:")]
    if ids and any(value != profile["project_id"] for value in ids):
        issue(report, "identity_mismatch", name, "CURRENT project_id differs from explicit profile")
    if len(ids) > 1:
        issue(report, "repeated_current_identity", name, "Repeated current identity fields require integrator review", "warning")
    headings = [(i + 1, line) for i, line in enumerate(lines) if re.match(r"^#{1,4}\s+.*(?:当前|本轮|本次)", line)]
    unbounded = [h for h in headings if h[0] <= boundary]
    if len(unbounded) > 1:
        issue(report, "multiple_current_headings", name, "Multiple current-sounding sections before the history boundary; content meaning is unknown", "warning")
    if any(n > boundary for n, _ in headings):
        issue(report, "historical_current_heading", name, "Current-sounding headings occur after the configured history boundary; excluded from context", "warning")
    report["context"] = [{"label": "入口声明，未做语义核验", "source": name,
                          "history_boundary_line": boundary + 1 if boundary < len(lines) else None,
                          "fields": fields[:20], "excerpt": "\n".join(lines[:min(boundary, 28)])[:4000]}]


def owned(value, kind):
    need(isinstance(value, dict) and value.get("generated_by") == OWNER and value.get("schema") == "project-check-" + kind + "/v1",
         "unowned_cache", "Unknown file at tool-owned cache path; preserve it")
    copy = dict(value)
    seal = copy.pop("integrity", None)
    need(seal == fingerprint(copy), "cache_tampered", "Tool cache was changed or is incomplete; preserve it")
    return value


def seal(kind, **value):
    value.update(schema="project-check-" + kind + "/v1", generated_by=OWNER)
    value["integrity"] = fingerprint(value)
    return value


def atomic(root, name, data):
    path = safe(root, name)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".check-", suffix=".tmp", delete=False) as stream:
            temp = stream.name
            stream.write(data); stream.flush(); os.fsync(stream.fileno())
        safe(root, name)  # Recheck components before replacing, never follow a new link.
        os.replace(temp, path)
        need(read_bytes(root, name) == data, "write_readback", "Atomic write readback differs: " + name)
    finally:
        if temp and os.path.exists(temp):
            os.unlink(temp)  # only this invocation's NamedTemporaryFile


def cache_dir(root, profile_name):
    base = ".local/project-check/" + digest(profile_name.encode("utf-8"))[:16]
    safe(root, base)
    ignored = git(root, "check-ignore", "--no-index", "--quiet", "--", base + "/receipt.json", allow_failure=True)
    need(ignored.returncode == 0, "cache_not_ignored", "Ignore .local/ before using the cache; the checker does not edit .gitignore")
    tracked = git(root, "ls-files", "-z", "--", base).stdout
    need(not tracked, "cache_tracked", "Tool cache must not be tracked by Git")
    return base


@contextmanager
def writer_lock(root, base):
    name = base + "/check.lock"
    path = safe(root, name)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError as exc:
        raise CheckError("writer_lock", "Existing checker lock; preserve and coordinate with the writer") from exc
    token = os.urandom(16).hex().encode()
    with os.fdopen(fd, "wb") as stream:
        stream.write(token)
    try:
        need(not safe(root, base + "/repair-journal.json").exists(), "repair_journal", "Interrupted repair journal exists; preserve for owner review")
        yield
    finally:
        if safe(root, name).is_file() and read_bytes(root, name) == token:
            path.unlink()


def receipt_read(root, base):
    return owned(read_json(root, base + "/receipt.json"), "receipt")


def cache_read(root, base, receipt):
    data = read_bytes(root, base + "/context.json")
    need(digest(data) == receipt["cache_sha256"], "cache_tampered", "Derived context differs from the owned receipt; preserve it")
    return owned(json.loads(data.decode("utf-8")), "context")


def binding(root, profile_name, profile):
    sources = sorted(set([profile_name, *profile["entries"].values(), *profile.get("related_paths", []),
                          *backbone_paths(profile)]))
    hashes = {}
    for name in sources:
        try:
            hashes[name] = digest(read_bytes(root, name))
        except CheckError as exc:
            hashes[name] = {"unread": exc.code}
    return {"profile_sha256": digest(read_bytes(root, profile_name)), "sources": hashes}


def context_cache(report, bound):
    return seal("context", binding=bound, context=report["context"], method_version=report.get("method_version"),
                notice="Derived cache only. CURRENT declarations are not semantic verification.")


def finish(report):
    report["status"] = "blocked" if any(i["severity"] == "error" for i in report["issues"]) else "checked_with_unknowns"
    return report


def normalization_still_valid(root, closed):
    source = "index" if closed["delivery"] == "index" else closed["object"]
    return all(text_normalization_allowed(root, name, source) for name in closed.get("normalized_paths", []))


def backbone_paths(profile):
    review = profile.get("backbone_review")
    return (review["structure"], review["record"]) if review else ()


def check_backbone(root, profile, report, tree=None):
    if not profile.get("backbone_review"):
        return
    review = backbone_tool()
    api = backbone_api()
    try:
        result = review.inspect(root, profile, api, tree)
    except (CheckError, OSError, ValueError, TypeError, KeyError) as exc:
        result = {"state": "invalid", "findings": [{"code": getattr(exc, "code", "backbone_input"),
                                                    "message": str(exc)}]}
    report["backbone_review"] = result
    report["coverage"]["backbone_review"] = result["state"]
    # Working-source issues remain visible so enter can establish a repair baseline.
    # Delivery refuses malformed sources, while valid pending/deferred work stays visible.
    severity = "error" if result["state"] == "invalid" and tree is not None else "warning"
    for finding in result["findings"]:
        issue(report, "backbone_" + finding["code"].removeprefix("backbone_"),
              profile["backbone_review"]["structure"], finding["message"], severity)


def precheck(root, profile_name, profile, command, extra=()):
    report = base_report(command, root, profile_name, profile)
    writer_checks(root, profile, report)
    inspect(root, profile_name, profile, report, extra)
    if command == "enter":
        check_backbone(root, profile, report)
    return report


def content_scope(profile_name, profile, report, paths=()):
    names = {profile_name, *profile["entries"].values(), *profile.get("related_paths", []), *backbone_paths(profile), *paths}
    if report["coverage"].get("methods") == "declared_package_and_entries_verified":
        # Only package/entry paths that were actually hash-verified above.
        methods = profile["methods"]
        names.add(methods["adoption"])
        names.update(report.get("method_dependencies", []))
    return sorted(names)


def enter(root, profile_name, renew=False, paths=()):
    root = repository(root)
    profile = load_profile(root, profile_name)
    paths = sorted(set(relative(p) for p in paths))
    report = precheck(root, profile_name, profile, "enter", paths)
    base = cache_dir(root, profile_name)
    with writer_lock(root, base):
        scope = content_scope(profile_name, profile, report, paths)
        bound = binding(root, profile_name, profile)
        name = base + "/receipt.json"
        if safe(root, name).exists():
            previous = receipt_read(root, base)
            cache_read(root, base, previous)
            need(previous["repo"] == str(root) and previous["profile"] == profile_name,
                 "receipt_identity", "Receipt belongs to another checkout/profile")
            if not renew:
                need(set(paths) <= set(previous["content_paths"]), "entry_scope_change", "Existing receipt has no starting content baseline for newly declared paths; reconcile at save with --include-existing, or finish and renew")
                need(previous["profile_sha256"] == bound["profile_sha256"], "profile_drift", "Profile changed since enter; reconcile the original receipt")
                report.update(receipt=name, baseline_head=previous["baseline"]["head"], receipt_reused=True)
                report["coverage"]["content_fingerprints"] = {"paths": previous["content_paths"], "outside_scope": "metadata_only_content_unknown"}
                if previous["context_binding"] != bound:
                    issue(report, "context_stale", base + "/context.json", "Derived context is stale; repair can preview a bounded rebuild", "warning")
                return finish(report)
            need(previous.get("closed") is not None, "receipt_open", "Original entry has no successful index/commit save; reconcile it before --renew")
            need(fingerprint(snapshot(root, previous["closed"]["content_paths"])) == previous["closed"]["snapshot_sha256"],
                 "receipt_drift", "Content/index/HEAD changed after the last save; reconcile with save before --renew")
            need(normalization_still_valid(root, previous["closed"]), "normalization_drift", "Git text normalization policy changed after save")
        else:
            need(not safe(root, base + "/context.json").exists(), "unowned_cache", "Unknown context cache exists without a receipt")
        if any(i["severity"] == "error" for i in report["issues"]):
            return finish(report)
        snap = snapshot(root, scope)
        context = context_cache(report, bound)
        # Pre-existing modifications are recorded with content, not porcelain M flags.
        head_tree = commit_tree(root, snap["head"])[1] if snap["head"] else {}
        dirty = []
        head_contents = object_hashes(root, {name: item for name, item in head_tree.items() if name in scope})
        for name in set(snap["files"]) | set(head_tree):
            item = snap["files"].get(name)
            if name not in head_tree and item and item.get("kind") == "missing":
                continue
            if item is None or item.get("kind") != "file" or name not in head_tree:
                dirty.append(name)
            elif head_tree[name] != snap["index"].get(name):
                dirty.append(name)
            elif name in scope and not matches_object(root, name, item, head_contents[name], snap["head"]):
                dirty.append(name)
        receipt = seal("receipt", repo=str(root), profile=profile_name, project_id=profile["project_id"],
                       profile_sha256=bound["profile_sha256"], baseline=snap, known_modified=sorted(dirty),
                       context_binding=bound, cache_sha256=digest(encoded(context)), closed=None, content_paths=scope)
        need(len(encoded(receipt)) <= MAX_TEXT, "size_limit", "Receipt exceeds the bounded 8 MiB cache; reduce checkout scope outside this tool")
        need(snapshot(root, scope) == snap and binding(root, profile_name, profile) == bound,
             "baseline_drift", "Sources changed during enter; no receipt written")
        atomic(root, base + "/context.json", encoded(context))
        atomic(root, base + "/receipt.json", encoded(receipt))
        report.update(receipt=base + "/receipt.json", baseline_head=snap["head"], known_modified=sorted(dirty))
        report["coverage"]["content_fingerprints"] = {"paths": scope, "outside_scope": "metadata_only_content_unknown"}
    return finish(report)


def read_bytes_unbounded(root, name):
    path = safe(root, name)
    need(path.is_file(), "missing_file", "Missing regular file: " + name)
    return path.read_bytes()


def blob_unbounded(root, item):
    need(item["mode"] in ("100644", "100755") and item["stage"] == "0", "unsupported_object", "Unsupported Git object")
    return git(root, "cat-file", "blob", item["oid"]).stdout


def object_hashes(root, tree):
    """Read trusted object IDs in one Git process; never invoke conversion filters."""
    result = {}
    process = subprocess.Popen(["git", "-C", str(root), "cat-file", "--batch"],
                               stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               env=subprocess_environment())
    try:
        for name, item in tree.items():
            if item["mode"] not in ("100644", "100755"):
                result[name] = None
                continue
            process.stdin.write((item["oid"] + "\n").encode("ascii")); process.stdin.flush()
            header = process.stdout.readline().split()
            need(len(header) == 3 and header[1] == b"blob", "git_object", "Invalid batch blob response")
            size = int(header[2])
            raw = hashlib.sha256()
            normalized = hashlib.sha256()
            tail = b""
            while size:
                block = process.stdout.read(min(size, 1024 * 1024))
                need(bool(block), "git_object", "Truncated Git object")
                size -= len(block)
                raw.update(block)
                combined = tail + block
                tail = b"\r" if combined.endswith(b"\r") else b""
                normalized.update((combined[:-1] if tail else combined).replace(b"\r\n", b"\n"))
            normalized.update(tail)
            need(process.stdout.read(1) == b"\n", "git_object", "Invalid batch object terminator")
            result[name] = {"raw": raw.hexdigest(), "normalized": normalized.hexdigest()}
        process.stdin.close()
        need(process.wait() == 0, "git_object", "Git batch failed")
        return result
    finally:
        if process.poll() is None:
            process.kill(); process.wait()
        process.stdout.close(); process.stderr.close()
        if not process.stdin.closed:
            process.stdin.close()


def matches_object(root, name, file_state, hashes, source="index"):
    if hashes is None:
        return False
    if file_state["sha256"] == hashes["raw"]:
        return True
    data = read_bytes_unbounded(root, name)
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return False
    return (b"\0" not in data and digest(data.replace(b"\r\n", b"\n")) == hashes["normalized"]
            and text_normalization_allowed(root, name, source))


def repair(root, profile_name, apply=False, plan_id=None):
    need(apply or plan_id is None, "plan_argument", "--plan is only valid with --apply")
    root = repository(root)
    profile = load_profile(root, profile_name)
    report = precheck(root, profile_name, profile, "repair")
    base = cache_dir(root, profile_name)
    with writer_lock(root, base):
        receipt = receipt_read(root, base)
        cache_read(root, base, receipt)
        bound = binding(root, profile_name, profile)
        need(receipt["profile_sha256"] == bound["profile_sha256"], "profile_drift", "Profile changed since enter")
        need(receipt["repo"] == str(root) and receipt["profile"] == profile_name, "receipt_identity", "Receipt identity differs")
        need(not any(i["severity"] == "error" for i in report["issues"]), "repair_checks", "Resolve reported structural/writer issues before cache repair")
        current = snapshot(root, receipt["content_paths"])
        target = context_cache(report, bound)
        after = dict(receipt)
        after.pop("integrity")
        after.update(cache_sha256=digest(encoded(target)), context_binding=bound)
        after["integrity"] = fingerprint(after)
        plan_name = base + "/repair-plan.json"
        if not apply:
            if safe(root, plan_name).exists():
                owned(read_json(root, plan_name), "plan")
            plan = seal("plan", source=current, profile_sha256=bound["profile_sha256"], binding=bound,
                        receipt_before=fingerprint(receipt), receipt_after=after,
                        target_before=receipt["cache_sha256"], target_after=target)
            atomic(root, plan_name, encoded(plan))
            report.update(plan_id=plan["integrity"], changes=[] if target == cache_read(root, base, receipt) else [base + "/context.json"],
                          action="preview", plan=plan_name)
            return finish(report)
        need(plan_id is not None, "plan_required", "Apply requires --plan from a prior preview")
        plan = owned(read_json(root, plan_name), "plan")
        need(plan["integrity"] == plan_id, "plan_mismatch", "Plan ID differs")
        need(plan["source"] == current and plan["binding"] == bound and plan["profile_sha256"] == bound["profile_sha256"],
             "baseline_drift", "HEAD/index/content/profile changed after preview; make a fresh plan")
        if receipt == plan["receipt_after"] and read_bytes(root, base + "/context.json") == encoded(plan["target_after"]):
            report.update(action="unchanged", plan_id=plan_id)
            return finish(report)
        need(fingerprint(receipt) == plan["receipt_before"] and receipt["cache_sha256"] == plan["target_before"],
             "receipt_drift", "Receipt or target changed after preview")
        need(snapshot(root, receipt["content_paths"]) == current and binding(root, profile_name, profile) == bound,
             "baseline_drift", "Source changed immediately before repair")
        journal_name = base + "/repair-journal.json"
        atomic(root, journal_name, encoded(seal("journal", plan_id=plan_id, receipt_before=receipt,
                                               target_before=cache_read(root, base, receipt), receipt_after=plan["receipt_after"])))
        atomic(root, base + "/context.json", encoded(plan["target_after"]))
        atomic(root, base + "/receipt.json", encoded(plan["receipt_after"]))
        need(snapshot(root, receipt["content_paths"]) == current and binding(root, profile_name, profile) == bound,
             "baseline_drift", "Source changed during repair; journal preserved for review")
        need(receipt_read(root, base) == plan["receipt_after"], "write_readback", "Receipt readback mismatch")
        cache_read(root, base, plan["receipt_after"])
        safe(root, journal_name).unlink()
        report.update(action="applied", plan_id=plan_id, changed=[base + "/context.json"])
    return finish(report)


def save(root, profile_name, paths, delivery="index", commit=None, include_existing=()):
    root = repository(root)
    profile = load_profile(root, profile_name)
    paths = sorted(set(relative(p) for p in paths))
    need(bool(paths), "scope_required", "save requires explicit --paths")
    acknowledged = set(relative(p) for p in include_existing)
    need(acknowledged <= set(paths), "scope_acknowledgement", "--include-existing must be within --paths")
    report = precheck(root, profile_name, profile, "save", paths)
    base = cache_dir(root, profile_name)
    with writer_lock(root, base):
        receipt = receipt_read(root, base)
        cache_read(root, base, receipt)
        bound = binding(root, profile_name, profile)
        need(receipt["repo"] == str(root) and receipt["profile"] == profile_name, "receipt_identity", "Receipt identity differs")
        need(receipt["profile_sha256"] == bound["profile_sha256"], "profile_drift", "Profile changed since enter")
        scope = sorted(set(receipt["content_paths"]) | set(paths))
        current = snapshot(root, scope)
        baseline = receipt["baseline"]
        if receipt["context_binding"] != bound:
            issue(report, "context_stale", base + "/context.json", "Run repair preview/apply to rebuild stale owned context")
        for name in sorted(set(baseline["files"]) | set(current["files"])):
            if baseline["files"].get(name) != current["files"].get(name) and name not in paths:
                if name in receipt["content_paths"]:
                    issue(report, "outside_scope_content", name, "Content/metadata changed since enter outside delivery paths; original integrator must reconcile")
                else:
                    issue(report, "outside_scope_metadata", name, "Out-of-scope metadata changed; content was not read and remains unknown. Coordinate with its owner if relevant.", "warning")
        for name in paths:
            if name not in receipt["content_paths"] and baseline["files"].get(name, {}).get("kind") not in (None, "missing"):
                report["unknown"].append("No entry-time content fingerprint for newly claimed path: " + name)
                if name not in acknowledged:
                    issue(report, "missing_content_baseline", name, "Existing path was outside entry content scope; review provenance and explicitly --include-existing, or enter with --paths before work")
            if name in receipt["known_modified"] and name not in acknowledged:
                issue(report, "preexisting_scope", name, "Already modified at enter; review ownership and use --include-existing for this path")
        for name in sorted(set(baseline["index"]) | set(current["index"])):
            if baseline["index"].get(name) != current["index"].get(name) and name not in paths:
                issue(report, "outside_scope_index", name, "Index changed since enter outside declared paths")
        if delivery == "commit":
            selected, tree = commit_tree(root, commit)
            need(current["head"] == selected, "head_delivery", "--commit must be current HEAD, not a stale historical tree")
            if baseline["head"]:
                need(git(root, "merge-base", "--is-ancestor", baseline["head"], selected, allow_failure=True).returncode == 0,
                     "head_history", "Delivery does not descend from entry HEAD")
        elif delivery == "index":
            tree = current["index"]
            selected = "index"
            if current["head"] != baseline["head"]:
                issue(report, "head_changed", "HEAD", "HEAD changed since entry; use --delivery commit --commit <current SHA> to reconcile the delivered tree")
        elif delivery == "worktree":
            tree = None
            selected = "worktree"
            report["unknown"].append("Worktree preview does not verify a staged or committed delivery and does not close the receipt.")
        else:
            raise CheckError("delivery_mode", "Unknown delivery mode")
        if tree is not None:
            normalized_paths = set()
            actual = base_report("save", root, profile_name, profile)
            inspect(root, profile_name, profile, actual, paths, tree)
            check_backbone(root, profile, report, tree)
            report["issues"].extend(i for i in actual["issues"] if i not in report["issues"])
            report["delivery_dependencies"] = actual["dependencies"]
            report["delivery_context"] = actual["context"]
            # An unchanged dirty entry still cannot supply context that is absent
            # from the delivery object. Unrelated dirty business files may remain.
            entry_names = {profile_name, *profile["entries"].values(), *profile.get("related_paths", [])}
            for name in backbone_paths(profile):
                if name in tree or os.path.lexists(safe(root, name)):
                    entry_names.add(name)
            if profile.get("methods"):
                entry_names.add(profile["methods"]["adoption"])
            for name in sorted(entry_names):
                try:
                    need(name in tree, "delivery_missing", "Declared entry is absent from delivery")
                    work_bytes, object_bytes = read_bytes(root, name), blob(root, tree[name])
                    need(same_content(work_bytes, object_bytes, root, name, selected),
                         "delivery_entry_stale", "Entry content in delivery differs from the inspected working entry")
                    if work_bytes != object_bytes:
                        normalized_paths.add(name)
                except CheckError as exc:
                    issue(report, exc.code, name, str(exc))
            head_tree = commit_tree(root, baseline["head"])[1] if baseline["head"] else {}
            for name in backbone_paths(profile):
                if name in head_tree and name not in tree:
                    issue(report, "backbone_record_removed", name, "Preserve existing review inputs in a configured project")
            changed = [name for name in set(head_tree) | set(tree) if head_tree.get(name) != tree.get(name)]
            for name in sorted(changed):
                if name not in paths:
                    issue(report, "delivery_outside_scope", name, "Actual delivery contains changes outside explicit --paths, including pre-existing staged changes")
            for name in paths:
                try:
                    file_state = current["files"].get(name)
                    if file_state is None or file_state.get("kind") == "missing":
                        need(name not in tree, "delivery_stale", "Deleted working file still exists in delivery")
                    else:
                        need(name in tree, "delivery_missing", "Declared file is absent from delivery")
                        work_bytes, object_bytes = read_bytes_unbounded(root, name), blob_unbounded(root, tree[name])
                        need(same_content(work_bytes, object_bytes, root, name, selected),
                             "delivery_stale", "Actual delivery content differs from working file")
                        if work_bytes != object_bytes:
                            normalized_paths.add(name)
                except CheckError as exc:
                    issue(report, exc.code, name, str(exc))
            report["coverage"]["delivery"] = {"object": selected, "kind": delivery, "direct_dependencies_checked": True,
                                             "content_comparison": "bytes_or_Git_declared_UTF8_text_EOL_normalization"}
        else:
            check_backbone(root, profile, report)
            report["coverage"]["delivery"] = "unknown_worktree_only"
        report.update(receipt=base + "/receipt.json", baseline_head=baseline["head"], current_head=current["head"], paths=paths)
        report["coverage"]["content_fingerprints"] = {"paths": scope, "outside_scope": "metadata_only_content_unknown"}
        need(snapshot(root, scope) == current and binding(root, profile_name, profile) == bound,
             "baseline_drift", "Content/index/HEAD changed during save")
        if not any(i["severity"] == "error" for i in report["issues"]) and tree is not None:
            updated = dict(receipt)
            updated.pop("integrity")
            updated["closed"] = {"delivery": delivery, "object": selected, "paths": paths,
                                 "content_paths": scope, "normalized_paths": sorted(normalized_paths),
                                 "snapshot_sha256": fingerprint(current)}
            updated["integrity"] = fingerprint(updated)
            atomic(root, base + "/receipt.json", encoded(updated))
    return finish(report)


def gate(root, profile_name):
    """Read-only local commit gate; successful save(index) is necessary, not acceptance."""
    root = repository(root)
    profile = load_profile(root, profile_name)
    report = base_report("gate", root, profile_name, profile)
    writer_checks(root, profile, report)
    base = cache_dir(root, profile_name)
    need(not safe(root, base + "/check.lock").exists(), "writer_lock", "Checker writer lock exists")
    need(not safe(root, base + "/repair-journal.json").exists(), "repair_journal", "Repair journal requires owner review")
    receipt = receipt_read(root, base)
    cache_read(root, base, receipt)
    need(receipt["repo"] == str(root) and receipt["profile"] == profile_name, "receipt_identity", "Receipt identity differs")
    closed = receipt.get("closed")
    need(isinstance(closed, dict) and closed.get("delivery") == "index", "save_required", "Run enter and a successful save --delivery index before this commit")
    bound = binding(root, profile_name, profile)
    need(bound["profile_sha256"] == receipt["profile_sha256"] and bound == receipt["context_binding"],
         "gate_drift", "Profile or context sources changed after save; rerun repair/save")
    need(fingerprint(snapshot(root, closed["content_paths"])) == closed["snapshot_sha256"], "gate_drift", "HEAD/index/scoped content or metadata changed after save; rerun save with explicit scope")
    need(normalization_still_valid(root, closed), "normalization_drift", "Git text normalization policy changed after save; rerun save")
    if profile.get("backbone_review"):
        check_backbone(root, profile, report, index_tree(root))
    report["coverage"]["delivery"] = "last_index_save_fingerprint_verified"
    report["coverage"]["structure"] = "reused_from_successful_save"
    report["unknown"].append("This local Git gate can be bypassed; it is not an automatic desktop entry trigger or proof of authorization.")
    report["paths"] = closed["paths"]
    report["coverage"]["content_fingerprints"] = {"paths": closed["content_paths"], "outside_scope": "metadata_only_content_unknown"}
    return finish(report)


def collaboration_tool(name, args, deadline):
    tool = Path(__file__).with_name(name + ".py")
    if not tool.is_file():
        return {"status": "unavailable", "reason": "tool_not_in_method_package"}
    try:
        proc = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(tool), *map(str, args)],
                              stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8",
                              timeout=deadline, env=subprocess_environment())
        value = json.loads(proc.stdout)
    except (OSError, ValueError, subprocess.SubprocessError):
        return {"status": "unavailable", "reason": "local_tool_failed_or_timed_out"}
    if not isinstance(value, dict):
        return {"status": "unavailable", "reason": "invalid_tool_result"}
    if proc.returncode and value.get("availability") != "unavailable":
        return {"status": "unavailable", "reason": "local_tool_rejected_configuration"}
    return value


def git_hook_status(root, profile_name, verified):
    if not verified:
        return {"status": "unverified", "next_action": "Verify the adopted package before checking the Git gate."}
    config = git(root, "config", "--local", "--get", "teamGovernance.python", allow_failure=True)
    args = ["install", "--repo", root, "--profile", profile_name]
    if not config.returncode:
        args += ["--python", config.stdout.decode("utf-8", "replace").strip()]
    preview = collaboration_tool("project_hook", args, 40)
    if preview.get("status") == "already_installed":
        return {"status": "installed", "version": preview.get("version")}
    if preview.get("status") == "preview":
        return {"status": "setup_pending", "next_action": "Use team-onboard to preview and install this checkout's gate."}
    return {"status": "unavailable", "next_action": "Run project_hook install preview to inspect the local conflict."}


def monitor_status(root, observe):
    try:
        configured = safe(root, ".local/work-coordination/config.json").is_file()
    except (CheckError, OSError):
        return {"status": "unavailable", "freshness": "unknown", "client_trigger": "unverified",
                "next_action": "Reconcile the boundary of this checkout's local monitoring configuration."}
    if not configured:
        return {"status": "not_configured", "freshness": "unknown", "client_trigger": "unverified",
                "next_action": "Use team-onboard to configure a shared source after the first commit and remote setup."}
    args = ["--repo", root]
    status = collaboration_tool("coordination", args + ["status"], 25)
    info = {"status": status.get("status", "unavailable"),
            "hook_definition": status.get("hook_file", "unknown"),
            "thoth_hook_binding": status.get("thoth_hook_binding", "unknown"), "client_trigger": "unverified",
            "freshness": "unknown"}
    if info["status"] != "configured":
        info["next_action"] = "Inspect coordination.py status and reconcile the pinned local monitoring configuration."
    elif observe:
        observed = collaboration_tool("coordination", args + ["--timeout", "20", "run", "check"], 25)
        if observed.get("availability") == "available":
            info.update(freshness="observed", observation=observed)
        else:
            info.update(freshness="unavailable", failure_stage=observed.get("failureStage", observed.get("reason")),
                        next_action="Restore remote access or configuration and retry; dependent source freshness is unknown.")
    else:
        info["next_action"] = "Use --observe-remote with authorization for a fresh check of this configured source."
    return info


def available_method_info(path, adopted, adopted_hash):
    if path is None:
        return {"status": "not_supplied"}
    release = collaboration_tool("methods", ["verify", "--package", path], 25)
    if release.get("status") != "verified":
        return {"status": "unverified", "next_action": "Obtain and verify the complete release package."}
    version = release.get("version")
    if version == adopted:
        try:
            observed_hash = digest(read_bytes(checked_absolute(path), "release.json"))
        except (CheckError, OSError):
            return {"status": "unverified", "next_action": "Obtain and verify the complete release package."}
        if observed_hash != adopted_hash:
            return {"status": "same_version_conflict", "version": version,
                    "next_action": "Ask the method maintainer to reconcile the differing release manifests."}
        return {"status": "same_version", "version": version}
    status = "other_verified_version"
    if isinstance(adopted, str) and isinstance(version, str):
        def release_order(value):
            core, _, suffix = value.partition("-")
            return tuple(map(int, core.split("."))), not bool(suffix)
        if release_order(version) > release_order(adopted):
            status = "update_available"
    return {"status": status, "version": version,
            "next_action": "Review the available version with the project maintainer. Adoption is an explicit action."}


def thoth_status(root, project_id, context_id):
    if context_id is None:
        return {"status": "not_requested", "next_action": "Use the explicitly configured, authorized --thoth-context for this work."}
    try:
        spec = spec_from_file_location("team_thoth_updates", Path(__file__).with_name("thoth_updates.py"))
        tool = module_from_spec(spec)
        sys.modules[spec.name] = tool
        spec.loader.exec_module(tool)
        result = tool.collect(root, project_id, context_id)
        if not isinstance(result, dict) or not isinstance(result.get("status"), str):
            raise ValueError("Invalid inbox result")
        return result
    except Exception:
        # Never emit transport errors or replay local cache if access could not be confirmed.
        return {"status": "unavailable", "next_action": "Check the local Thoth context, approved origin and private connection, then retry."}


def add_collaboration_checks(result, args):
    if result["status"] == "blocked":
        return
    root = Path(result["repo"])
    coverage = result["coverage"]
    version = result.get("method_version")
    result["collaboration"] = {
        "methods": {"status": coverage.get("methods", "unknown"), "version": version,
                    "available_release": available_method_info(args.available_method_package, version, result.get("method_manifest_sha256"))},
        "git_hook": git_hook_status(root, result["profile"], bool(version)),
        "git_monitor": monitor_status(root, args.observe_remote),
        "thoth_updates": thoth_status(root, result["project_id"], args.thoth_context),
        "backbone_review": {"status": coverage.get("backbone_review", "not_configured")},
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("enter", "repair", "save", "gate"):
        p = sub.add_parser(name)
        p.add_argument("--repo", required=True)
        p.add_argument("--profile", required=True)
        p.add_argument("--format", choices=("json", "text"), default="json")
        if name in ("enter", "save"):
            p.add_argument("--observe-remote", action="store_true", help="Check the authorized, locally configured Git source")
            p.add_argument("--thoth-context", help="Explicit locally approved Thoth work-context ID")
            p.add_argument("--available-method-package", help="Verified release to compare with this checkout's adoption")
        if name == "enter":
            p.add_argument("--renew", action="store_true")
            p.add_argument("--paths", nargs="+", default=[])
        if name == "repair":
            p.add_argument("--apply", action="store_true")
            p.add_argument("--plan")
        if name == "save":
            p.add_argument("--paths", nargs="+", required=True)
            p.add_argument("--include-existing", nargs="+", default=[])
            p.add_argument("--delivery", choices=("worktree", "index", "commit"), default="index")
            p.add_argument("--commit")
    args = parser.parse_args(argv)
    try:
        if args.command == "enter":
            result = enter(args.repo, args.profile, args.renew, args.paths)
        elif args.command == "repair":
            result = repair(args.repo, args.profile, args.apply, args.plan)
        elif args.command == "gate":
            result = gate(args.repo, args.profile)
        else:
            need((args.delivery == "commit") == bool(args.commit), "commit_argument", "--commit is required only with --delivery commit")
            result = save(args.repo, args.profile, args.paths, args.delivery, args.commit, args.include_existing)
        if args.command in ("enter", "save"):
            add_collaboration_checks(result, args)
    except (CheckError, OSError, ValueError, KeyError, TypeError) as exc:
        result = {"schema": "team-project-check-result/v1", "status": "blocked", "code": getattr(exc, "code", "invalid_input"),
                  "message": str(exc), "coverage": {"remaining_checks": "unknown_not_completed"}}
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=True))
    else:
        print(result["status"] + ": " + result.get("project_id", result.get("message", "")))
        for item in result.get("context", []):
            print(item["label"] + " — " + item["source"])
            for field in item["fields"][:8]:
                print("  " + field["declaration"] + " [" + field["source"] + "]")
        for item in result.get("issues", []):
            print(item["severity"] + " " + item["code"] + ": " + item["source"] + " — " + item["message"])
        if "plan_id" in result:
            print("plan_id: " + result["plan_id"])
        print("coverage: " + json.dumps(result.get("coverage", {}), ensure_ascii=False))
        if "collaboration" in result:
            print("collaboration: " + json.dumps(result["collaboration"], ensure_ascii=False))
        for unknown in result.get("unknown", []):
            print("unknown: " + unknown)
    return 2 if result["status"] == "blocked" else 0


if __name__ == "__main__":
    sys.exit(main())
