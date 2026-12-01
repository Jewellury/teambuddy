#!/usr/bin/env python3
"""Local project registration, recoverable creation, and fixed-commit observation.

Python 3.10+ and Git only. No push, implicit fetch, global Git configuration,
business command, cleanup of an existing checkout, or automatic history rewrite.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
import os
from pathlib import Path as StandardPath, PurePosixPath
import re
import stat
import subprocess
import sys
import uuid
from urllib.parse import urlsplit


def plain_path(value):
    """Keep identity, registry paths and Git argv independent of the Windows IO prefix."""
    result = os.fspath(value)
    if os.name == "nt":
        if result.startswith("\\\\?\\UNC\\"):
            return "\\\\" + result[8:]
        if result.startswith("\\\\?\\"):
            return result[4:]
    return result


class Path(type(StandardPath())):
    """A lexical pathlib path whose OS calls support Windows extended-length IO.

    str()/as_posix() remain ordinary paths for Git, JSON and comparisons. Only
    os.fspath() adds the native prefix, so deep atomic temp/pack files work even
    on Windows machines without the global long-path policy enabled.
    """
    def __fspath__(self):
        value = str(self)
        if os.name == "nt" and self.is_absolute() and not value.startswith("\\\\?\\"):
            return "\\\\?\\UNC\\" + value[2:] if value.startswith("\\\\") else "\\\\?\\" + value
        return value

SCHEMA = "team-projects/v2"
MAP_SCHEMA = "checkout-map/v1"
TX_SCHEMA = "project-operation/v1"
ENTRIES = {
    "readme": "README.md", "rules": "AGENTS.md",
    "current": "ai-workplace/CURRENT.md", "decisions": "ai-workplace/DECISIONS.md",
    "work": "ai-workplace/work.json",
}
OPTIONAL_ENTRIES = {"structure": "ai-workplace/map-structure.json",
                    "backbone_review": "ai-workplace/backbone-review.json"}
MAX_ENTRY = 2 * 1024 * 1024
MAX_SCAN = 250000


class ProjectError(Exception):
    def __init__(self, code, message, **details):
        super().__init__(message)
        self.code, self.details = code, details


def fail(code, message, **details):
    raise ProjectError(code, message, **details)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def linked(path):
    info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info, "st_file_attributes", 0) & 0x400)


def checked_path(value):
    path = Path(plain_path(os.path.abspath(plain_path(value))))
    for item in reversed((path, *path.parents)):
        if item.exists() or item.is_symlink():
            if linked(item):
                fail("PATH_LINK", "路径含符号链接或 junction，未跟随。", path=str(item))
    return path


def within(child, root):
    try:
        child.relative_to(root)
        return True
    except ValueError:
        return False


def same_path(a, b):
    return os.path.normcase(os.path.abspath(plain_path(a))) == os.path.normcase(os.path.abspath(plain_path(b)))


def relative(value):
    if not isinstance(value, str) or not value or "\\" in value or ":" in value:
        fail("INVALID_PATH", "登记入口须为仓内 POSIX 相对路径。")
    pieces = value.split("/")
    if value.startswith("/") or any(p in ("", ".", "..") or p.lower() == ".git" for p in pieces):
        fail("INVALID_PATH", "登记入口不得越界、归一化逃逸或指向 Git 元数据。")
    if any(ord(c) < 32 for c in value):
        fail("INVALID_PATH", "路径不得包含控制字符。")
    return str(PurePosixPath(value))


def project_id(value, *, new=False):
    pattern = r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*" if new else r"[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)*"
    if not isinstance(value, str) or not re.fullmatch(pattern, value) or len(value) > 80:
        fail("PROJECT_ID", "新建项目ID使用不超过80字符的小写字母、数字和短横线；既有ID保留大小写。")
    if value.upper() in {"CON", "PRN", "AUX", "NUL", *(f"COM{i}" for i in range(1, 10)), *(f"LPT{i}" for i in range(1, 10))}:
        fail("PROJECT_ID", "project_id 不能是系统保留名称。")
    return value


def nonempty(value, name):
    if not isinstance(value, str) or not value.strip() or len(value) > 300 or any(ord(c) < 32 for c in value):
        fail("FIELD", f"{name} 须为非空单行文本，最多300字符。")
    return value


def valid_ref(value):
    if not isinstance(value, str) or not (re.fullmatch(r"[0-9a-fA-F]{40}", value) or re.fullmatch(r"refs/(heads|tags)/[^\s~^:?*\[\\]+", value)):
        fail("READ_REF", "read_ref 须为完整 refs/heads/...、refs/tags/... 或40位提交 SHA。")
    if ".." in value or "@{" in value or value.endswith(("/", ".", ".lock")) or "//" in value or any(p.startswith(".") or p.endswith(".lock") for p in value.split("/")):
        fail("READ_REF", "read_ref 不是有效 Git 引用。")
    return value


def remote_url(value):
    if value in (None, ""):
        return ""
    nonempty(value, "remote_url")
    if re.fullmatch(r"git@[A-Za-z0-9.-]+:[A-Za-z0-9._/-]+", value):
        return value
    parsed = urlsplit(value)
    if parsed.scheme not in ("https", "http", "ssh", "file") or parsed.query or parsed.fragment:
        fail("REMOTE_URL", "只支持无凭据的 HTTP(S)、SSH 或显式 file:// 仓库地址。")
    if parsed.password is not None or (parsed.scheme in ("http", "https") and parsed.username is not None):
        fail("REMOTE_CREDENTIALS", "共享登记不得包含连接凭据。")
    if parsed.scheme != "file" and not parsed.hostname:
        fail("REMOTE_URL", "仓库地址缺少主机。")
    if parsed.scheme == "file" and parsed.netloc not in ("", "localhost"):
        fail("REMOTE_URL", "file:// 仅用于明确的本机仓库。")
    return value


def redact(message):
    return re.sub(r"(https?://)[^/@\s]+@", r"\1<redacted>@", str(message))[:2000]


def exception_details(exc):
    details = dict(getattr(exc, "details", {}))
    if isinstance(exc, OSError):
        details.update(reason=redact(exc), exception=type(exc).__name__, errno=exc.errno)
        if getattr(exc, "winerror", None) is not None:
            details["winerror"] = exc.winerror
        for field in ("filename", "filename2"):
            if getattr(exc, field, None) is not None:
                details[field] = redact(plain_path(getattr(exc, field)))
    return details


def git(root, *args, check=True, timeout=60):
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_") and k.upper() != "THOTH_MCP_TOKEN"}
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never",
               GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1")
    command = ["git", "-c", f"safe.directory={root.as_posix()}", "-c", "core.quotePath=false", "-c", "core.longpaths=true",
               "-c", "core.hooksPath=" + str(root / ".git-disabled-hooks"), "-C", str(root), *args]
    try:
        result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as exc:
        fail("GIT_EXECUTION", "Git 命令未可靠完成。", reason=redact(exc))
    if check and result.returncode:
        fail("GIT_FAILED", "Git 命令失败；没有将未完成操作视为成功。", reason=redact(result.stderr.decode("utf-8", "replace")))
    return result


def text_git(root, *args, check=True):
    return git(root, *args, check=check).stdout.decode("utf-8", "strict").strip()


def repository_root(path):
    path = checked_path(path)
    if not path.is_dir() or not (path / ".git").exists():
        fail("NOT_REPOSITORY_ROOT", "必须指定独立仓库或 linked worktree 根目录。", path=str(path))
    checked_path(path / ".git")
    found = Path(text_git(path, "rev-parse", "--show-toplevel"))
    if not same_path(found, path):
        fail("NOT_REPOSITORY_ROOT", "指定路径与 Git 返回根目录不一致。", path=str(path))
    return path


def common_dir(root):
    found = Path(text_git(root, "rev-parse", "--git-common-dir"))
    return checked_path(found if found.is_absolute() else root / found)


def inspect_repository(path, max_entries=MAX_SCAN):
    root = repository_root(path)
    common = common_dir(root)
    start_head = text_git(root, "rev-parse", "--verify", "HEAD", check=False) or None
    start_status = git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all").stdout
    known = {}
    for field in git(root, "worktree", "list", "--porcelain", "-z").stdout.split(b"\0"):
        if field.startswith(b"worktree "):
            candidate = checked_path(field[9:].decode("utf-8"))
            if same_path(candidate, root) or not within(candidate, root):
                continue
            repository_root(candidate)
            if not same_path(common_dir(candidate), common):
                fail("WORKTREE_COMMON_DIR", "登记工作树的 common-dir 不匹配。", path=str(candidate))
            known[os.path.normcase(str(candidate))] = candidate
    visited, skipped_links, accepted = 0, [], []
    queue = [root]
    while queue:
        directory = queue.pop()
        if directory != root and os.path.normcase(str(directory)) in known:
            accepted.append(directory.relative_to(root).as_posix())
            continue
        with os.scandir(directory) as children:
            for child in children:
                visited += 1
                if visited > max_entries:
                    fail("SCAN_LIMIT", "未完成目录边界核验；未据此写入。", limit=max_entries)
                item = Path(plain_path(child.path))
                if child.name.lower() == ".git":
                    if directory != root:
                        fail("UNKNOWN_NESTED_REPOSITORY", "发现未登记为同仓工作树的下级 Git 仓，未自动纳管。", path=str(directory))
                    continue
                if linked(item):
                    skipped_links.append(item.relative_to(root).as_posix())
                elif child.is_dir(follow_symlinks=False):
                    queue.append(item)
    end_head = text_git(root, "rev-parse", "--verify", "HEAD", check=False) or None
    end_status = git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all").stdout
    if start_head != end_head or start_status != end_status:
        fail("CHECKOUT_CHANGED", "检查期间 HEAD 或工作区状态发生变化；请交当前整合者重查。")
    return {"path": str(root), "head": start_head,
            "branch": text_git(root, "branch", "--show-current") or None,
            "common_dir": str(common), "status_sha256": digest(start_status),
            "status_records": len([part for part in start_status.split(b"\0") if part]),
            "legal_nested_worktrees": sorted(accepted), "links_not_followed": skipped_links,
            "scanned_entries": visited,
            "scope": "目录边界与Git状态；不读取业务数据，不检查链接目标内容，不证明不存在其他写入端。"}


def read_json(path, default=None):
    path = checked_path(path)
    if not path.exists():
        if default is not None:
            return default
        fail("MISSING_FILE", "必要文件不存在。", path=str(path))
    if path.stat().st_size > 4 * MAX_ENTRY:
        fail("FILE_TOO_LARGE", "记录超过读取限额。", path=str(path))
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except (ValueError, UnicodeError):
        fail("INVALID_JSON", "文件不是有效 UTF-8 JSON。", path=str(path))


def validate_record(record):
    if not isinstance(record, dict):
        fail("RECORD", "项目记录须为 JSON 对象。")
    pid = project_id(record.get("project_id"))
    nonempty(record.get("display_name"), "display_name")
    nonempty(record.get("owner"), "owner")
    remote_url(record.get("remote_url"))
    valid_ref(record.get("read_ref"))
    if record.get("checkout_rel") != f"projects/{pid}":
        fail("CHECKOUT_REL", "默认跨机器 checkout_rel 固定为 projects/<project_id>；本机例外放映射。")
    authority = record.get("authority", {})
    if not isinstance(authority, dict) or authority.get("mode") not in ("legacy", "git", "thoth") or authority.get("status") not in ("local_candidate", "shared", "transition_pending"):
        fail("AUTHORITY", "authority 的模式或状态无效。")
    entries = record.get("entries")
    required_entries = set(ENTRIES)
    if authority["mode"] == "legacy":
        required_entries.remove("work")
    if not isinstance(entries, dict) or not required_entries <= set(entries) <= set(ENTRIES) | set(OPTIONAL_ENTRIES):
        fail("ENTRIES", "entries 需保留既有入口。legacy 可省略 work；另可明确登记 structure 和 backbone_review。")
    if "backbone_review" in entries and "structure" not in entries:
        fail("ENTRIES", "登记 backbone_review 时必须同时登记它的原 structure。")
    for value in entries.values():
        relative(value)
    adoption = record.get("adoption", {})
    if not isinstance(adoption, dict) or not isinstance(adoption.get("exceptions"), list) or not isinstance(adoption.get("status"), str) or "version" not in adoption:
        fail("ADOPTION", "adoption 需含 version/status/exceptions。")
    return record


def validate_registry(value):
    if not isinstance(value, dict) or value.get("schema") != SCHEMA or not isinstance(value.get("projects"), list):
        fail("REGISTRY_SCHEMA", "父级登记不符合 team-projects/v2。")
    nonempty(value.get("parent_project_id"), "parent_project_id")
    seen = set()
    for item in value["projects"]:
        validate_record(item)
        identity_key = item["project_id"].casefold()
        if identity_key in seen:
            fail("DUPLICATE_PROJECT", "父级登记存在重复项目ID（含仅大小写不同的ID）。")
        seen.add(identity_key)
    return value


def load_registry(parent):
    return validate_registry(read_json(parent / "PROJECTS.json",
                                       {"schema": SCHEMA, "parent_project_id": "team-governance", "projects": []}))


def load_mapping(parent):
    value = read_json(parent / ".local/checkouts.json", {"schema": MAP_SCHEMA, "paths": {}})
    if value.get("schema") != MAP_SCHEMA or not isinstance(value.get("paths"), dict):
        fail("MAPPING_SCHEMA", "本机映射不符合 checkout-map/v1。")
    registered = {p["project_id"].casefold(): p["project_id"] for p in load_registry(parent)["projects"]}
    seen = set()
    for pid, path in value["paths"].items():
        project_id(pid)
        key = pid.casefold()
        if key in seen:
            fail("DUPLICATE_MAPPING", "本机映射存在仅大小写不同的重复项目ID。")
        seen.add(key)
        if key in registered and registered[key] != pid:
            fail("PROJECT_ID_CASE", "本机映射须保留登记ID的原有大小写；未回退到另一个目录。", project_id=registered[key])
        if not isinstance(path, str) or not Path(path).is_absolute():
            fail("MAPPING_PATH", "本机路径必须为绝对路径。")
    return value


def find_record(parent, pid):
    project_id(pid)
    matches = [p for p in load_registry(parent)["projects"] if p["project_id"].casefold() == pid.casefold()]
    if not matches:
        fail("NOT_REGISTERED", "父级尚未登记此项目。", project_id=pid)
    if matches[0]["project_id"] != pid:
        fail("PROJECT_ID_CASE", "请使用登记ID的原有大小写；未创建别名或改写身份。", project_id=matches[0]["project_id"])
    return matches[0]


def parent_root(value):
    root = repository_root(value)
    checked_path(root / "PROJECTS.json")
    checked_path(root / ".local")
    return root


def require_ignored(parent, relative_path):
    result = git(parent, "check-ignore", "--no-index", "-q", "--", relative_path, check=False)
    if result.returncode != 0 or git(parent, "ls-files", "--", relative_path).stdout:
        fail("PARENT_IGNORE", "父仓须忽略且不得跟踪本机状态和子仓源码。", path=relative_path)


def ensure_parent_write_boundary(parent):
    require_ignored(parent, ".local/")
    for path in (parent / ".local/checkouts.json", parent / ".local/project-operations", parent / ".local/projects.lock"):
        checked_path(path)


def check_creation_target(parent, record, target):
    if same_path(target, parent / record["checkout_rel"]):
        require_ignored(parent, record["checkout_rel"])
        return
    if within(target, parent) or within(parent, target):
        fail("TARGET_BOUNDARY", "外置目标不得位于父仓内部或其祖先。")
    if not target.parent.is_dir():
        fail("TARGET_PARENT", "外置目标的直接父目录必须已存在。", path=str(target.parent))
    probe = git(target.parent, "rev-parse", "--absolute-git-dir", check=False)
    if probe.returncode == 0 or any((directory / ".git").exists() for directory in target.parents):
        fail("TARGET_NESTED_REPOSITORY", "外置目标位于另一 Git 仓范围内。", path=str(target))


def requested_target(parent, record, value):
    if value is not None and not Path(value).is_absolute():
        fail("TARGET_PATH", "--path 需要本机绝对路径。")
    target = checked_path(value or parent / record["checkout_rel"])
    check_creation_target(parent, record, target)
    return target


def atomic_json(path, value):
    path = checked_path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp-" + uuid.uuid4().hex)
    try:
        with temporary.open("xb") as stream:
            stream.write(json_bytes(value))
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()  # Only this invocation's exclusively-created temporary file.


@contextlib.contextmanager
def parent_lock(parent):
    ensure_parent_write_boundary(parent)
    directory = parent / ".local"
    directory.mkdir(exist_ok=True)
    lock = directory / "projects.lock"
    token = uuid.uuid4().hex
    try:
        with lock.open("x", encoding="utf-8") as stream:
            json.dump({"token": token, "pid": os.getpid()}, stream)
    except FileExistsError:
        fail("PARENT_LOCKED", "已有登记写入锁；先核实整合者和恢复条件，不自动抢锁。", path=str(lock))
    try:
        yield
    finally:
        if lock.exists() and read_json(lock).get("token") == token:
            lock.unlink()


def merge_registration(parent, record, target, check_only=False):
    registry, mapping = load_registry(parent), load_mapping(parent)
    if same_path(target, parent) or within(parent, target):
        fail("PARENT_AS_CHILD", "不能将父仓自身或其祖先登记为子仓。")
    existing = next((r for r in registry["projects"] if r["project_id"].casefold() == record["project_id"].casefold()), None)
    if existing is not None and existing["project_id"] != record["project_id"]:
        fail("DUPLICATE_PROJECT", "已有仅大小写不同的项目ID；保留原身份，未重复登记。", project_id=existing["project_id"])
    aliases = [pid for pid in mapping["paths"] if pid.casefold() == record["project_id"].casefold() and pid != record["project_id"]]
    if aliases:
        fail("PROJECT_ID_CASE", "已有本机映射使用不同大小写；先核对原身份，未重复登记。", project_id=aliases[0])
    if existing is not None and existing != record:
        fail("REGISTRATION_CONFLICT", "已有登记内容不同；需审查明确变更，未覆盖。", project_id=record["project_id"])
    identity = repository_identity(record.get("remote_url"))
    if identity and any(r["project_id"] != record["project_id"] and repository_identity(r.get("remote_url")) == identity
                        for r in registry["projects"]):
        fail("REMOTE_IDENTITY_CONFLICT", "同一仓库地址已登记为另一项目，不能静默认领。")
    current = mapping["paths"].get(record["project_id"])
    if current is not None and not same_path(current, target):
        fail("MAPPING_CONFLICT", "已有本机映射指向另一目录；未替换。", project_id=record["project_id"])
    if any(pid != record["project_id"] and same_path(path, target) for pid, path in mapping["paths"].items()):
        fail("DUPLICATE_CHECKOUT", "同一 checkout 已登记为另一项目，未重复认领。")
    if check_only:
        return
    if existing is None:
        registry["projects"].append(record)
        atomic_json(parent / "PROJECTS.json", registry)
    if current is None:
        mapping["paths"][record["project_id"]] = str(target)
        atomic_json(parent / ".local/checkouts.json", mapping)
    if find_record(parent, record["project_id"]) != record or not same_path(load_mapping(parent)["paths"][record["project_id"]], target):
        fail("REGISTRATION_READBACK", "登记与本机映射回读未一致。")


def validate_remote(root, record):
    url = record.get("remote_url") or ""
    if not url:
        return
    actual = text_git(root, "remote", "get-url", "origin", check=False)
    if actual != url:
        fail("REMOTE_MISMATCH", "现有仓的 origin 与登记地址不一致；未更改远端。")


def validate_identity(root, record):
    path = checked_path(root / record["entries"]["readme"])
    if path.is_file() and path.stat().st_size <= MAX_ENTRY:
        if not identity_matches(path.read_text(encoding="utf-8-sig"), record["project_id"]):
            fail("PROJECT_ID_CONFLICT", "已有README声明不同project_id，未改写或重复登记。")


def identity_matches(body, project):
    identities = re.findall(r"^project_id:[ \t]*([^\r\n]*?)[ \t]*$", body, re.M)
    return all(pid == project for pid in identities)


def scaffold(record, goal=None):
    pid, name = record["project_id"], record["display_name"]
    current = {"project_id": pid, "status": "ready", "active_task": None,
               "next_action": "从唯一工作记录确定下一项已授权工作；尚无正式任务时由负责人明确。",
               "artifacts": ["README.md", "AGENTS.md", "ai-workplace/DECISIONS.md", "ai-workplace/work.json"],
               "baseline_commit": "none"}
    profile = {"schema": "team-project-check-profile/v1", "project_id": pid,
               "entries": {key: record["entries"][key] for key in ENTRIES}, "related_paths": [],
               "methods": {"adoption": ".team-governance/adoption.json", "expected_version": record["adoption"]["version"]},
               "writer_checks": {"locks": ["ai-workplace/work.json.lock"], "journals": []}}
    structure = {"schema": "thoth-collaboration-structure/v1", "projectId": pid,
                 "backbone": {"mode": "exploring", "itemIds": []}, "relations": []}
    if goal is not None:
        structure["currentFocus"] = goal
    profile["backbone_review"] = {"structure": OPTIONAL_ENTRIES["structure"],
                                  "record": OPTIONAL_ENTRIES["backbone_review"]}
    return {
        OPTIONAL_ENTRIES["structure"]: json_bytes(structure).decode("utf-8"),
        "README.md": f"# {name}\n\nproject_id: {pid}\n\n先读 [项目规则](AGENTS.md)、[当前接续](ai-workplace/CURRENT.md)、[决定](ai-workplace/DECISIONS.md)及[工作记录](ai-workplace/work.json)。从[项目目标与主干](ai-workplace/map-structure.json)查看已明确的方向。\n\n代码、测试和产品说明按实际技术栈组织。本项目有独立 Git 历史，父级通过 PROJECTS.json 登记；本机路径不作为跨机器依据。\n\n共同规范与 Skill 来自父级 team-governance 的锁定发布版本；安装副本不得独立维护，取得失败明确缺口。尚未声明任何业务功能或部署验收完成。\n",
        "AGENTS.md": f"# {name} 协作入口\n\nproject_id: {pid}\n\n本文件补充项目具体规则。先读 README、ai-workplace/CURRENT.md 与有效决定；工作事实只在 ai-workplace/work.json 维护，CURRENT 是接续索引。项目明确要求优先于父级通用默认。\n\n同一 checkout 同时只有一个写入和 Git 整合端；并行使用隔离 worktree，保留未知修改。提交只纳入已核验归属的路径；push、外部发送和生产操作遵守相应授权。\n\n代码、测试和正式运行工具按工程用途保存；AI过程材料在 ai-workplace，临时草稿在忽略的 ai-workplace/scratch。必要证据和依赖进入交付，凭据和业务原始数据不得随治理记录共享。\n\n本仓检查配置为 ai-workplace/project-check.json。初始化后或首次在本机进入，由 team-onboard 核验锁定方法与本机钩子；已有有效安装直接复用，不能把生成配置称作已安装。涉及写入时 work-resume 先检查进入状态，work-save 收口核对实际交付。\n\n保存、接续与复盘由 AI 在已有授权内完成；人保留目标取舍与成果接受。无新认识不制造复盘文档。首次业务任务先补充真实启动方式与验收条件，不执行示例作为授权。\n",
        "ai-workplace/CURRENT.md": "# 当前接续\n\n```json\n" + json.dumps(current, ensure_ascii=False, indent=2) + "\n```\n\n本项目尚未验收业务功能；工作状态以 work.json 为准。父级登记和本机初始化不代表远端已共享。\n",
        "ai-workplace/DECISIONS.md": "# 项目决定导航\n\n正式工作决定保存在 work.json；本页通过 operation_id 引用它，按需补充分析和反馈，不另维护生效状态。只记录实际发生的关键选择；没有决定不预造决定卡。\n",
        "ai-workplace/README.md": "# AI过程材料\n\nCURRENT 是唯一接续索引，work.json 是唯一工作及正式决定记录，DECISIONS 提供决定导航与补充分析。按需要建立方案、证据、案例；无实质新内容不建文件。\n\n临时探索放 scratch，收尾将必要代码、工具和证据提升到适当交付位置，清理仅本次明确归属的无用途文件。勿以放进此目录代替整理。\n",
        "ai-workplace/project-check.json": json_bytes(profile).decode("utf-8"),
        ".gitattributes": "* text=auto eol=lf\n/.team-governance/versions/** -text\n",
        ".gitignore": "__pycache__/\n*.pyc\n.venv*/\nnode_modules/\n.env\n.env.*\n!.env.example\n!.env.template\n.local/\nai-workplace/scratch/\n",
    }


def work_tool():
    # The invoked release, not the business parent's mutable maintenance source.
    path = checked_path(Path(__file__).parent / "work.py")
    if not path.is_file():
        fail("MISSING_WORK_TOOL", "初始化依赖同版本 tools/work.py；请补齐发布包，不创建半套状态格式。")
    return path


def initialize_work(parent, target, record):
    command = [sys.executable, os.fspath(work_tool()), "init", "--file", os.fspath(target / record["entries"]["work"]),
               "--project-id", record["project_id"], "--owner", record["owner"], "--apply"]
    if record.get("remote_url"):
        command += ["--remote", record["remote_url"], "--ref", record["read_ref"]]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
    try:
        reply = json.loads(result.stdout.decode("utf-8-sig"))
    except (ValueError, UnicodeError):
        reply = {}
    if result.returncode or reply.get("ok") is not True or not (target / record["entries"]["work"]).is_file():
        fail("WORK_INIT_FAILED", "唯一工作记录初始化未完成；登记事务保留待恢复。", exit_code=result.returncode)


def owned_target(target, txid):
    for marker in (target / ".project-init-owner", target / ".git/team-project-operation"):
        if marker.is_file() and read_json(marker).get("transaction_id") == txid:
            return True
    return False


def ensure_scaffold(parent, target, record, txid, goal=None):
    if target.exists():
        if not owned_target(target, txid):
            fail("TARGET_NOT_OWNED", "目标已存在但无本事务创建凭据；保留并交整合者核实。")
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.mkdir()
        atomic_json(target / ".project-init-owner", {"transaction_id": txid})
    if not (target / ".git").exists():
        if any(path.name.lower() == ".git" for path in target.iterdir()):
            fail("GIT_MARKER", "Git 元数据路径异常。")
        git(target, "init", "--initial-branch=" + record["read_ref"][11:], "--template=")
    repository_root(target)
    atomic_json(target / ".git/team-project-operation", {"transaction_id": txid})
    initial_marker = target / ".project-init-owner"
    if initial_marker.exists() and read_json(initial_marker).get("transaction_id") == txid:
        initial_marker.unlink()
    for name, body in scaffold(record, goal).items():
        destination = checked_path(target / name)
        data = body.encode("utf-8")
        if destination.exists():
            if not destination.is_file() or destination.read_bytes() != data:
                fail("SCAFFOLD_CONFLICT", "待恢复初始化文件已被其他内容修改，未覆盖。", path=name)
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            with destination.open("xb") as stream:
                stream.write(data)
    url = record.get("remote_url") or ""
    actual = text_git(target, "remote", "get-url", "origin", check=False)
    if actual and actual != url:
        fail("REMOTE_MISMATCH", "待恢复仓的 origin 已变化，未覆盖。")
    if url and not actual:
        git(target, "remote", "add", "origin", url)
    initialize_work(parent, target, record)


def method_tool(name, *args, tool_dir=None):
    tool = checked_path((tool_dir or Path(__file__).parent) / (name + ".py"))
    if not tool.is_file():
        fail("MISSING_METHOD_TOOL", "调用包缺少本机方法接入工具。", tool=name)
    env = {k: v for k, v in os.environ.items() if k.upper() != "THOTH_MCP_TOKEN"}
    proc = subprocess.run([sys.executable, "-I", "-B", str(tool), *map(str, args)],
                          capture_output=True, encoding="utf-8", errors="replace", timeout=100, env=env)
    try:
        result = json.loads(proc.stdout)
    except ValueError:
        result = {}
    if not isinstance(result, dict):
        result = {}
    if proc.returncode or not (result.get("status") or result.get("state")):
        fail("METHOD_STEP_FAILED", "本机方法接入步骤未完成。", tool=name,
             reason=redact(result.get("error", result.get("message", ""))))
    return result


def checked_package(path, version):
    package = checked_path(path)
    manifest_path = checked_path(package / "release.json")
    manifest_hash = digest(manifest_path.read_bytes())
    result = method_tool("methods", "verify", "--package", package)
    if result.get("version") != version or digest(manifest_path.read_bytes()) != manifest_hash:
        fail("PACKAGE_VERSION", "方法包需匹配调用版本并在核验期间保持一致。", expected=version)
    return {"path": str(package), "sha256": manifest_hash}


def ensure_method_installation(target, record, pin):
    version = record["adoption"]["version"]
    adoption_path = checked_path(target / ".team-governance/adoption.json")
    if checked_path(target / ".team-governance/install-journal.json").exists():
        fail("METHOD_RECOVERY_REQUIRED", "先按 methods.py recover 核对中断安装，再恢复项目事务。")
    if checked_path(target / ".local/method-install.lock").exists():
        fail("METHOD_LOCKED", "已有方法安装写入锁。先核对写端，再恢复项目事务。")
    if not adoption_path.exists():
        if checked_package(pin["path"], version) != pin:
            fail("PACKAGE_CHANGED", "方法包与原事务锁定的摘要不同。")
        method_tool("methods", "install", "--package", pin["path"], "--target", target,
                    "--expect-package-sha256", pin["sha256"])
    package = target / ".team-governance/versions" / version
    adoption = read_json(adoption_path)
    if (adoption.get("schema") != "team-method-adoption/v1" or adoption.get("version") != version
            or adoption.get("source_package_sha256") != pin["sha256"]
            or checked_package(package, version)["sha256"] != pin["sha256"]):
        fail("ADOPTION_CONFLICT", "子仓实际采用与原事务的版本或摘要不同，未覆盖。")
    entries = adoption.get("entry_hashes", {})
    expected = {f".agents/skills/{item.name}/SKILL.md"
                for item in checked_path(package / "skills").iterdir() if item.is_dir()}
    if set(entries) != expected or any(digest(checked_path(target / relative(name)).read_bytes()) != value
                                       for name, value in entries.items()):
        fail("ADOPTION_ENTRY_CONFLICT", "子仓方法发现入口与采用记录不符，未覆盖。")
    return {"status": "adopted", "version": version}


def ensure_initial_backbone_review(target, record, pin):
    if checked_package(pin["path"], record["adoption"]["version"]) != pin:
        fail("PACKAGE_CHANGED", "主干基线须使用原事务锁定的发布包。")
    tool_dir = Path(pin["path"]) / "tools"
    args = ["--repo", target, "--profile", "ai-workplace/project-check.json"]
    current = method_tool("backbone_review", "check", *args, tool_dir=tool_dir)
    path = checked_path(target / record["entries"]["backbone_review"])
    if not path.exists():
        method_tool("backbone_review", "baseline", *args, "--expected", current["fingerprint"],
                    "--reason", "Record the first project structure on initialization",
                    "--evidence", record["entries"]["structure"], "--recorded-by", "project-init",
                    "--responsible-human", record["owner"], tool_dir=tool_dir)
        current = method_tool("backbone_review", "check", *args, tool_dir=tool_dir)
    if not path.is_file() or current.get("resolution") != "baseline" or current.get("state") != "current":
        fail("BACKBONE_BASELINE_CONFLICT", "初始复看基线没有通过读回；保留现有记录并核对归属。")


def ensure_git_hook(target):
    args = ["install", "--repo", target, "--profile", "ai-workplace/project-check.json"]
    preview = method_tool("project_hook", *args)
    if preview["status"] == "preview":
        method_tool("project_hook", *args, "--apply", "--expect-baseline", preview["baseline"])
    checked = method_tool("project_hook", *args)
    if checked["status"] != "already_installed":
        fail("HOOK_READBACK", "Git 门禁安装后的读回不一致。")
    return {"status": "installed", "version": checked["version"]}


def resolve_commit(root, ref):
    result = git(root, "rev-parse", "--verify", "--end-of-options", valid_ref(ref) + "^{commit}", check=False)
    if result.returncode:
        fail("REF_UNAVAILABLE", "本机无法取得指定提交；未fetch，也未用HEAD/旧工作区补齐。", read_ref=ref)
    return result.stdout.decode("ascii").strip()


def clone_metadata(parent, staging, record):
    result = git(parent, "-c", "protocol.file.allow=always", "clone", "--no-checkout", "--no-hardlinks",
                 "--template=", "--", record["remote_url"], str(staging), check=False, timeout=120)
    if result.returncode:
        fail("CLONE_FAILED", "所选仓克隆未完成；保留事务和可能的暂存目录，不覆盖现有工作区。",
             reason=redact(result.stderr.decode("utf-8", "replace")))


def checkout_registered_ref(root, ref):
    if ref.startswith("refs/heads/"):
        branch = ref[11:]
        remote_ref = "refs/remotes/origin/" + branch
        if git(root, "rev-parse", "--verify", ref, check=False).returncode:
            if git(root, "rev-parse", "--verify", remote_ref, check=False).returncode:
                git(root, "-c", "protocol.file.allow=always", "fetch", "--no-tags", "--no-recurse-submodules",
                    "origin", ref + ":" + remote_ref)
            git(root, "branch", "--", branch, remote_ref)
        git(root, "checkout", "--quiet", branch)
    else:
        git(root, "checkout", "--quiet", "--detach", resolve_commit(root, ref))


def clone_external(parent, target, record, transaction):
    # Reserve the final directory exclusively. Move only this transaction's
    # Git metadata, so a racing directory can never be replaced by a rename.
    owner = checked_path(target / ".project-init-owner")
    if not target.exists():
        target.mkdir()
        atomic_json(owner, {"transaction_id": transaction})
    if not owned_target(target, transaction):
        fail("TARGET_NOT_OWNED", "外置目标无本次事务创建凭据，保留现场。")
    staging = checked_path(target / (".clone-" + transaction[:8]))
    gitdir = checked_path(target / ".git")
    if not gitdir.exists():
        if {item.name for item in target.iterdir()} - {owner.name, staging.name}:
            fail("CHECKOUT_CONFLICT", "外置暂存目标含有未知内容，未安装克隆。")
        if not staging.exists():
            clone_metadata(parent, staging, record)
        repository_root(staging)
        validate_remote(staging, record)
        staged_gitdir = checked_path(staging / ".git")
        if {item.name for item in staging.iterdir()} != {".git"}:
            fail("CHECKOUT_CONFLICT", "无 checkout 暂存出现未知文件，未移动。")
        atomic_json(staged_gitdir / "team-project-operation",
                    {"transaction_id": transaction, "checkout_pending": True})
        staged_gitdir.rename(gitdir)
    repository_root(target)
    validate_remote(target, record)
    marker = checked_path(gitdir / "team-project-operation")
    state = read_json(marker)
    if state.get("transaction_id") != transaction:
        fail("TARGET_NOT_OWNED", "外置 Git 元数据的事务归属不匹配。")
    if state.get("checkout_pending"):
        if staging.exists():
            staging.rmdir()  # Only the now-empty transaction staging directory.
        if owner.exists() and read_json(owner).get("transaction_id") == transaction:
            owner.unlink()
        checkout_registered_ref(target, record["read_ref"])
        atomic_json(marker, {"transaction_id": transaction})
    resolve_commit(target, record["read_ref"])


def clone_selected(parent, target, record, transaction):
    if not same_path(target, parent / record["checkout_rel"]):
        return clone_external(parent, target, record, transaction)
    # Git for Windows has a bounded GIT_DIR buffer even with core.longpaths.
    # Keep the clone's temporary repository root short; the full ID is in the guard.
    staging = parent / ".local/project-clones" / transaction[:16]
    checked_path(staging)
    if target.exists():
        # Only recover the exact rename completed by this recorded transaction.
        if staging.exists():
            fail("CHECKOUT_CONFLICT", "目标目录与暂存clone同时存在，保留现场交整合者核实。")
        if not owned_target(target, transaction):
            fail("TARGET_NOT_OWNED", "目标不是本次clone事务创建的工作区；未自动认领。")
        repository_root(target)
        validate_remote(target, record)
        resolve_commit(target, record["read_ref"])
        return
    guard = staging.with_suffix(".owner.json")
    if guard.exists():
        if read_json(guard).get("transaction_id") != transaction:
            fail("TARGET_NOT_OWNED", "暂存目录归属不是本次clone事务。")
    else:
        if staging.exists():
            fail("TARGET_NOT_OWNED", "暂存目录预先存在而无本事务凭据，未使用。")
        atomic_json(guard, {"transaction_id": transaction})
    if not staging.exists():
        clone_metadata(parent, staging, record)
    repository_root(staging)
    validate_remote(staging, record)
    marker = staging / ".git/team-project-operation"
    if marker.exists() and not owned_target(staging, transaction):
        fail("TARGET_NOT_OWNED", "暂存clone的事务归属不匹配。")
    atomic_json(marker, {"transaction_id": transaction})
    checkout_registered_ref(staging, record["read_ref"])
    inspect_repository(staging)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        fail("TARGET_APPEARED", "克隆期间目标目录出现，未替换。")
    staging.rename(target)


def journal_path(parent, txid):
    if not re.fullmatch(r"[0-9a-f]{32}", txid):
        fail("TRANSACTION_ID", "transaction 必须是工具返回的32位ID。")
    return checked_path(parent / ".local/project-operations" / (txid + ".json"))


def finish_transaction(parent, journal):
    record = validate_record(journal["record"])
    target = checked_path(journal["target"])
    operation = journal["operation"]
    path = journal_path(parent, journal["transaction_id"])
    if operation in ("init", "obtain"):
        if not journal.get("external_target") and not same_path(target, parent / record["checkout_rel"]):
            fail("TRANSACTION_BOUNDARY", "初始化或 clone 目标超出原事务登记范围。")
        check_creation_target(parent, record, target)
    merge_registration(parent, record, target, check_only=True)
    if operation == "init":
        if not journal.get("scaffold_complete"):
            work_tool()
            journal["stage"] = "initialize_child_and_work"
            ensure_scaffold(parent, target, record, journal["transaction_id"], journal.get("goal"))
            journal["scaffold_complete"] = True
            atomic_json(path, journal)
        elif not owned_target(target, journal["transaction_id"]):
            fail("TARGET_NOT_OWNED", "待恢复子仓已失去原事务归属凭据，未改动。")
        if "backbone_review" in record["entries"] and not journal.get("backbone_baseline_complete"):
            journal["stage"] = "initial_backbone_review"
            atomic_json(path, journal)
            ensure_initial_backbone_review(target, record, journal["package"])
            journal["backbone_baseline_complete"] = True
            atomic_json(path, journal)
        for entry in ("structure", "backbone_review"):
            if entry in record["entries"] and not checked_path(target / record["entries"][entry]).is_file():
                fail("INIT_ENTRY_MISSING", "初始化登记的主干来源在本地缺失。", entry=entry)
    elif operation == "obtain":
        journal["stage"] = "clone_selected"
        clone_selected(parent, target, record, journal["transaction_id"])
    elif operation != "register":
        fail("TRANSACTION_OPERATION", "未知登记事务操作。")
    journal["stage"] = "inspect_child"
    observation = inspect_repository(target)
    validate_remote(target, record)
    validate_identity(target, record)
    journal["stage"] = "register_and_map"
    merge_registration(parent, record, target)
    journal["registration_complete"] = True
    if operation == "init" and journal.get("package"):
        journal["stage"] = "install_methods"
        atomic_json(path, journal)
        journal["methods"] = ensure_method_installation(target, record, journal["package"])
        journal["stage"] = "install_git_hook"
        atomic_json(path, journal)
        journal["git_hook"] = ensure_git_hook(target)
    journal.update(status="complete", stage="complete", error=None)
    atomic_json(path, journal)
    result = {"ok": True, "status": "local_candidate", "operation": operation,
            "transaction_id": journal["transaction_id"], "project_id": record["project_id"],
            "registration_complete": True, "shared_verified": False, "checkout": str(target),
            "methods": journal.get("methods", {"status": "not_requested"}),
            "git_hook": journal.get("git_hook", {"status": "not_requested"}),
            "observation": observation, "next_action": "审查入口和版本归属，获准发布后运行 projects.py verify-shared。"}
    if operation == "init":
        result["backbone_baseline"] = "recorded" if journal.get("backbone_baseline_complete") else "pending_explicit_adoption"
    return result


def start_transaction(parent, operation, record, target, goal=None, package=None):
    with parent_lock(parent):
        merge_registration(parent, record, target, check_only=True)
        journal = {"schema": TX_SCHEMA, "transaction_id": uuid.uuid4().hex, "operation": operation,
                   "status": "pending", "record": record, "target": str(target), "registration_complete": False}
        if operation in ("init", "obtain"):
            journal["external_target"] = not same_path(target, parent / record["checkout_rel"])
        if goal is not None:
            journal["goal"] = goal
        if package is not None:
            journal["package"] = package
        atomic_json(journal_path(parent, journal["transaction_id"]), journal)
        try:
            return finish_transaction(parent, journal)
        except Exception as exc:
            error = {"code": getattr(exc, "code", "IO_ERROR"), "message": redact(exc), **exception_details(exc)}
            journal.update(status="needs_attention", error=error)
            journal.setdefault("attempt_errors", []).append(error)
            with contextlib.suppress(Exception):
                atomic_json(journal_path(parent, journal["transaction_id"]), journal)
            fail("TRANSACTION_INCOMPLETE", "操作尚未闭环；保留现场，不宣布初始化完成。", transaction_id=journal["transaction_id"],
                 cause=getattr(exc, "code", "IO_ERROR"), stage=journal.get("stage"), cause_details=exception_details(exc),
                 registration_complete=journal["registration_complete"],
                 recovery="recover --parent <父仓> --transaction " + journal["transaction_id"] + " --apply")


def cmd_register(args):
    parent = parent_root(args.parent)
    record = validate_record(read_json(Path(args.record)))
    if record["authority"]["status"] == "shared":
        fail("UNVERIFIED_SHARED", "本地登记工具不能将未核验远端声明为shared。")
    target = checked_path(args.path)
    observation = inspect_repository(target, args.max_entries)
    validate_remote(target, record)
    validate_identity(target, record)
    ensure_parent_write_boundary(parent)
    merge_registration(parent, record, target, check_only=True)
    if not args.apply:
        return {"ok": True, "status": "preview", "operation": "register", "record": record, "observation": observation, "writes": ["PROJECTS.json", ".local/checkouts.json"]}
    return start_transaction(parent, "register", record, target)


def cmd_init(args):
    parent = parent_root(args.parent)
    pid = project_id(args.id, new=True)
    branch = valid_ref("refs/heads/" + args.branch)
    goal = getattr(args, "goal", None)
    if goal is not None:
        goal = nonempty(goal, "goal")
        if len(goal.encode("utf-16-le")) // 2 > 4000:
            fail("GOAL_LENGTH", "目标需要符合既有主干结构的4000字符上限。")
    name, owner, url = nonempty(args.name, "name"), nonempty(args.owner, "owner"), remote_url(args.remote)
    entries = {**ENTRIES, "structure": OPTIONAL_ENTRIES["structure"]}
    if getattr(args, "baseline_backbone", False):
        if not getattr(args, "package", None):
            fail("BACKBONE_PACKAGE", "初始复看基线需要同版本完整发布包。")
        entries["backbone_review"] = OPTIONAL_ENTRIES["backbone_review"]
    version_path = checked_path(Path(__file__).parent.parent / "VERSION")
    if not version_path.is_file():
        fail("MISSING_PACKAGE_VERSION", "调用包缺少VERSION，不能以父仓当前版本冒充锁定方法版本。")
    version = nonempty(version_path.read_text(encoding="utf-8-sig").strip(), "VERSION")
    record = {"project_id": pid, "display_name": name, "remote_url": url, "read_ref": branch, "owner": owner,
              "entries": entries, "checkout_rel": f"projects/{pid}",
              "authority": {"mode": "git", "status": "local_candidate", "branch": branch, "remote": "origin" if url else None},
              "adoption": {"version": version, "status": "pending", "exceptions": []}}
    validate_record(record)
    target = requested_target(parent, record, getattr(args, "path", None))
    ensure_parent_write_boundary(parent)
    merge_registration(parent, record, target, check_only=True)
    if target.exists():
        fail("TARGET_EXISTS", "新建目标已存在；旧仓用register，未完事务用recover，未覆盖。", path=str(target))
    work_tool()
    package_arg = getattr(args, "package", None)
    package = checked_package(package_arg, version) if package_arg else None
    expected_hash = getattr(args, "expect_package_sha256", None)
    if expected_hash is not None and (package is None or package["sha256"] != expected_hash):
        fail("PACKAGE_CHANGED", "发布包摘要与预演不一致；请核对原版本并重新预演。")
    if not args.apply:
        writes = list(scaffold(record, goal)) + [record["entries"]["work"], "<父仓>/PROJECTS.json", "<父仓>/.local/checkouts.json"]
        if package:
            writes += [".team-governance/", ".agents/skills/", ".local/", ".git/hooks/pre-commit", ".git/config"]
        if "backbone_review" in entries:
            writes.append(entries["backbone_review"])
        return {"ok": True, "status": "preview", "operation": "init", "record": record, "checkout": str(target),
                "package": package, "writes": writes}
    return start_transaction(parent, "init", record, target, goal, package)


def mapped_checkout(parent, record):
    configured = load_mapping(parent)["paths"].get(record["project_id"])
    return checked_path(configured or parent / record["checkout_rel"])


def cmd_obtain(args):
    parent = parent_root(args.parent)
    record = find_record(parent, args.id)
    mapped = load_mapping(parent)["paths"].get(record["project_id"])
    value = getattr(args, "path", None)
    if mapped:
        target = checked_path(mapped)
        if value and (not Path(value).is_absolute() or not same_path(value, target)):
            fail("MAPPING_CONFLICT", "已有本机映射指向另一目录，保留原址。", path=str(target))
        observation = inspect_repository(target, args.max_entries)
        validate_remote(target, record)
        return {"ok": True, "status": "already_mapped", "project_id": record["project_id"], "observation": observation, "network_used": False}
    target = requested_target(parent, record, value)
    if target.exists():
        fail("TARGET_EXISTS", "目标已有工作区但没有映射；请显式register核对归属，不替换或自动认领。", path=str(target))
    if not record.get("remote_url"):
        fail("NO_REMOTE", "此项目尚无仓库地址，不能clone。")
    ensure_parent_write_boundary(parent)
    if not args.apply:
        return {"ok": True, "status": "preview", "operation": "obtain", "project_id": record["project_id"], "remote_url": record["remote_url"], "checkout": str(target), "network_used": False}
    return start_transaction(parent, "obtain", record, target)


def read_entries(root, record, commit, include_content=False):
    entries, findings, unknowns = {}, [], []
    if "work" not in record["entries"]:
        entries["work"] = {"path": None, "status": "not_registered"}
        unknowns.append({"code": "WORK_ENTRY_NOT_REGISTERED", "entry": "work",
                         "message": "旧项目未登记独立工作正文；不从CURRENT或设计导航推定正式工作状态。"})
    for key, path in record["entries"].items():
        tree = git(root, "ls-tree", "-z", commit, "--", path).stdout
        records = [part for part in tree.split(b"\0") if part]
        if len(records) != 1:
            findings.append({"code": "ENTRY_MISSING", "entry": key, "path": path})
            continue
        header, actual = records[0].split(b"\t", 1)
        mode, kind, oid = header.decode("ascii").split(" ")
        if actual.decode("utf-8") != path or mode not in ("100644", "100755") or kind != "blob":
            findings.append({"code": "ENTRY_NOT_REGULAR", "entry": key, "path": path})
            continue
        size = int(text_git(root, "cat-file", "-s", oid))
        if size > MAX_ENTRY:
            findings.append({"code": "ENTRY_TOO_LARGE", "entry": key, "path": path})
            continue
        content = git(root, "cat-file", "blob", oid).stdout
        item = {"path": path, "blob": oid, "sha256": digest(content), "bytes": len(content)}
        if include_content:
            try:
                item["content"] = content.decode("utf-8-sig")
            except UnicodeError:
                findings.append({"code": "ENTRY_NOT_UTF8", "entry": key, "path": path})
        entries[key] = item
    return {"project_id": record["project_id"], "read_ref": record["read_ref"], "commit": commit,
            "authority_declared": record["authority"], "remote_verified": False,
            "entries": entries, "findings": findings, "unknowns": unknowns, "ok": not findings}


def snapshot_one(parent, record, include_content=False):
    root = repository_root(mapped_checkout(parent, record))
    validate_remote(root, record)
    return read_entries(root, record, resolve_commit(root, record["read_ref"]), include_content)


def repository_identity(url):
    if not isinstance(url, str) or not url:
        return None
    value = re.sub(r"^git@([^:]+):", r"ssh://git@\1/", url)
    parsed = urlsplit(value)
    default_port = {"http": 80, "https": 443, "ssh": 22}.get(parsed.scheme)
    if parsed.hostname == "gitee.com" and parsed.port in (None, default_port):
        slug = parsed.path.strip("/").casefold().removesuffix(".git")
        return ("gitee.com", slug)
    return url


def observe_shared_ref(root, url, ref):
    if not url:
        return {"status": "not_shared", "reason": "remote_not_configured", "ref": ref}
    if not ref.startswith("refs/"):
        return {"status": "unknown", "reason": "no_advertised_ref_for_pinned_commit", "ref": ref}
    git_args = ["-c", "protocol.file.allow=always"]
    def advertise():
        result = git(root, *git_args, "ls-remote", "--exit-code", "--refs", "--", url, ref,
                     check=False, timeout=20)
        if result.returncode == 2:
            return None
        if result.returncode:
            fail("SHARED_UNAVAILABLE", "无法访问登记远端或核验权限。")
        lines = result.stdout.decode("ascii").splitlines()
        if len(lines) != 1 or not re.fullmatch(r"[0-9a-f]{40}\t" + re.escape(ref), lines[0]):
            fail("SHARED_REF", "远端未返回准确的单一引用。")
        return lines[0].split("\t", 1)[0]

    first = advertise()
    if first is None:
        return {"status": "not_shared", "reason": "remote_ref_missing", "ref": ref}
    if git(root, "cat-file", "-e", first + "^{commit}", check=False).returncode:
        fetched = git(root, *git_args, "fetch", "--no-tags", "--no-recurse-submodules",
                      "--no-write-fetch-head", "--refmap=", "--", url, ref, check=False, timeout=30)
        if fetched.returncode:
            fail("SHARED_UNAVAILABLE", "登记远端的固定对象未取得。")
    commit = resolve_commit(root, first)
    if advertise() != first:
        fail("SHARED_REF_CHANGED", "远端引用在检查期间移动；重新读取后再确认。")
    return {"status": "observed", "ref": ref, "commit": commit}


def observe_shared_registry(root, commit, local_record):
    tree = git(root, "ls-tree", commit, "--", "PROJECTS.json").stdout.decode("ascii").strip()
    entry = re.fullmatch(r"100(?:644|755) blob ([0-9a-f]{40})\tPROJECTS\.json", tree)
    if not entry:
        return {"status": "conflict" if tree else "not_shared",
                "reason": "remote_registry_invalid" if tree else "remote_registry_missing"}
    blob = entry[1]
    if int(text_git(root, "cat-file", "-s", blob)) > MAX_ENTRY:
        return {"status": "conflict", "reason": "remote_registry_too_large"}
    content = git(root, "cat-file", "blob", blob).stdout
    try:
        remote = validate_registry(json.loads(content))
    except (ProjectError, ValueError, TypeError, KeyError):
        return {"status": "conflict", "reason": "remote_registry_invalid"}
    pid = local_record["project_id"]
    identity = repository_identity(local_record.get("remote_url"))
    match = next((record for record in remote["projects"] if record["project_id"].casefold() == pid.casefold()), None)
    conflicting_repo = identity and any(record["project_id"] != pid and repository_identity(record.get("remote_url")) == identity
                                        for record in remote["projects"])
    if conflicting_repo:
        return {"status": "conflict", "reason": "same_remote_other_project_id"}
    if match is None:
        return {"status": "not_shared", "reason": "project_not_in_remote_registry"}
    if (repository_identity(match.get("remote_url")) != identity
            or any(match[key] != local_record[key] for key in ("project_id", "read_ref", "entries"))
            or any(match["authority"].get(key) != local_record["authority"].get(key)
                   for key in ("mode", "branch"))):
        return {"status": "conflict", "reason": "remote_registration_differs"}
    return {"status": "verified"}


def check_shared_side(root, url, ref, inspect):
    observed = {"ref": ref}
    try:
        observed = observe_shared_ref(root, url, ref)
        if observed["status"] == "observed":
            observed.update(inspect(root, observed["commit"]))
        return observed
    except ProjectError as exc:
        return {**observed, "status": "unknown", "reason": exc.code}
    except (OSError, ValueError, KeyError, TypeError):
        return {**observed, "status": "unknown", "reason": "remote_record_unreadable"}


def observe_shared_child(root, commit, record):
    snapshot = read_entries(root, record, commit)
    findings = snapshot["findings"]
    readme = snapshot["entries"].get("readme")
    if readme:
        content = git(root, "cat-file", "blob", readme["blob"]).stdout.decode("utf-8-sig")
        if not identity_matches(content, record["project_id"]):
            findings.append({"code": "PROJECT_ID_CONFLICT", "entry": "readme", "path": readme["path"]})
    work = snapshot["entries"].get("work")
    if work and record["authority"]["mode"] == "git":
        try:
            ledger = json.loads(git(root, "cat-file", "blob", work["blob"]).stdout)
        except ValueError:
            ledger = {}
        if not isinstance(ledger, dict) or ledger.get("schema") != "team-work/v1":
            findings.append({"code": "WORK_SCHEMA_CONFLICT", "entry": "work", "path": work["path"]})
        else:
            authority = ledger.get("authority", {})
            expected_ref = record["authority"].get("branch", record["read_ref"])
            if (ledger.get("project_id") != record["project_id"] or not isinstance(authority, dict)
                    or authority.get("mode") != "git" or authority.get("ref") != expected_ref
                    or repository_identity(authority.get("remote")) != repository_identity(record["remote_url"])):
                findings.append({"code": "WORK_AUTHORITY_CONFLICT", "entry": "work", "path": work["path"]})
    return {"status": "conflict" if findings else "verified", "entries": snapshot["entries"],
            "findings": findings, "unknowns": snapshot["unknowns"]}


def cmd_verify_shared(args):
    parent = parent_root(args.parent)
    record = find_record(parent, args.id)
    parent_ref = valid_ref(args.parent_ref)
    if not parent_ref.startswith("refs/heads/"):
        fail("PARENT_REF", "父共享登记需要明确的完整分支引用。")
    parent_url = remote_url(args.parent_remote)
    parent_result = check_shared_side(parent, parent_url, parent_ref,
                                      lambda root, commit: observe_shared_registry(root, commit, record))
    child_result = {"status": "not_shared", "reason": "remote_not_configured", "ref": record["read_ref"]}
    if record.get("remote_url"):
        try:
            child = repository_root(mapped_checkout(parent, record))
        except ProjectError as exc:
            child_result = {"status": "unknown", "reason": exc.code, "ref": record["read_ref"]}
        else:
            child_result = check_shared_side(child, record["remote_url"], record["read_ref"],
                                             lambda root, commit: observe_shared_child(root, commit, record))
    if find_record(parent, args.id) != record:
        fail("REGISTRY_CHANGED", "检查期间本机项目登记已变化。按当前登记重新执行共享核验。")
    states = {parent_result["status"], child_result["status"]}
    status = next((state for state in ("conflict", "unknown", "not_shared") if state in states), "verified")
    recovery = {
        "conflict": "固定并核对两个远端读回。相同仓地址、项目 ID 或入口冲突由当前整合者先协调。",
        "unknown": "恢复相应远端权限、网络或本机映射后，按同样参数重读。",
        "not_shared": "先读取最新父登记并保留其他成员项目项。按各仓现有授权以非强制方式发布后重读。",
        "verified": "如需接入 Thoth，由接源维护者按已核实的共享版本选择范围。",
    }
    return {"ok": status == "verified", "status": status, "shared_verified": status == "verified",
            "project_id": record["project_id"], "parent": parent_result, "child": child_result,
            "next_action": recovery[status]}


def cmd_snapshot(args):
    parent = parent_root(args.parent)
    records = [find_record(parent, args.id)] if args.id else load_registry(parent)["projects"]
    registry_hash = digest(json_bytes(load_registry(parent)))
    snapshots = []
    for record in records:
        try:
            snapshots.append(snapshot_one(parent, record, args.include_content))
        except ProjectError as exc:
            snapshots.append({"project_id": record["project_id"], "ok": False, "error": {"code": exc.code, "message": str(exc), **exc.details}})
    if digest(json_bytes(load_registry(parent))) != registry_hash:
        fail("REGISTRY_CHANGED", "读取期间父级登记发生变化，本次组合观察不完整。")
    status = "observed_with_unknowns" if any(item.get("unknowns") for item in snapshots) else "observed"
    return {"ok": all(item["ok"] for item in snapshots), "status": status, "schema": "project-snapshot/v1",
            "registry_sha256": registry_hash, "network_used": False, "projects": snapshots,
            "scope": "每子仓ref仅解析一次并固定自身commit；不证明远端新鲜、正式验收或语义正确，不回退到工作区。"}


def cmd_recover(args):
    parent = parent_root(args.parent)
    path = journal_path(parent, args.transaction)
    journal = read_json(path)
    if journal.get("schema") != TX_SCHEMA or journal.get("transaction_id") != args.transaction:
        fail("TRANSACTION_SCHEMA", "恢复记录结构不匹配。")
    if not args.apply:
        return {"ok": True, "status": "preview", "transaction": journal}
    with parent_lock(parent):
        try:
            if journal.get("status") == "complete":
                target = checked_path(journal["target"])
                merge_registration(parent, validate_record(journal["record"]), target, check_only=True)
                if not load_mapping(parent)["paths"].get(journal["record"]["project_id"]):
                    fail("MAPPING_MISSING", "完成事务的本机映射已被删除，需整合者核实，未重建。")
                return {"ok": True, "status": "already_complete", "transaction_id": args.transaction, "shared_verified": False}
            return finish_transaction(parent, journal)
        except Exception as exc:
            error = {"code": getattr(exc, "code", "IO_ERROR"), "message": redact(exc), **exception_details(exc)}
            journal.update(status="needs_attention", error=error)
            journal.setdefault("attempt_errors", []).append(error)
            with contextlib.suppress(Exception):
                atomic_json(path, journal)
            fail("TRANSACTION_INCOMPLETE", "恢复未闭环；保留现场与事务。", transaction_id=args.transaction,
                 cause=getattr(exc, "code", "IO_ERROR"), stage=journal.get("stage"),
                 registration_complete=journal.get("registration_complete"), cause_details=exception_details(exc),
                 recovery="recover --parent <父仓> --transaction " + args.transaction + " --apply")


class Parser(argparse.ArgumentParser):
    def error(self, message):
        fail("ARGUMENT", message)


def parser():
    cli = Parser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True, parser_class=Parser)
    inspect = commands.add_parser("inspect", help="只读检查子仓及合法 linked worktree")
    inspect.add_argument("--path", required=True)
    inspect.add_argument("--max-entries", type=int, default=MAX_SCAN)
    inspect.set_defaults(handler=lambda a: {"ok": True, "status": "observed", **inspect_repository(a.path, a.max_entries)})
    for name, handler in (("register", cmd_register), ("init", cmd_init), ("obtain", cmd_obtain), ("recover", cmd_recover)):
        sub = commands.add_parser(name)
        sub.add_argument("--parent", required=True)
        sub.add_argument("--apply", action="store_true", help="显式执行；省略时只预演")
        sub.set_defaults(handler=handler)
        if name in ("init", "obtain"):
            sub.add_argument("--id", required=True)
            sub.add_argument("--path", help="既定本机绝对目标目录；省略时保留父内默认")
        if name == "init":
            sub.add_argument("--package", help="与调用版本一致的完整发布包，用于同步安装方法和 Git 门禁")
            sub.add_argument("--expect-package-sha256", help="显式核对预演返回的发布清单摘要")
            sub.add_argument("--baseline-backbone", action="store_true", help="用锁定包建立并登记主干的初始采用基线")
            sub.add_argument("--name", required=True)
            sub.add_argument("--owner", required=True)
            sub.add_argument("--goal", help="已明确的新项目目标；若未提供，保留探索状态")
            sub.add_argument("--remote", default="")
            sub.add_argument("--branch", default="main")
        if name == "register":
            sub.add_argument("--record", required=True)
            sub.add_argument("--path", required=True)
        if name in ("register", "obtain"):
            sub.add_argument("--max-entries", type=int, default=MAX_SCAN)
        if name == "recover":
            sub.add_argument("--transaction", required=True)
    snap = commands.add_parser("snapshot", help="只读多仓固定提交入口；不联网")
    snap.add_argument("--parent", required=True)
    snap.add_argument("--id")
    snap.add_argument("--include-content", action="store_true", help="额外输出已登记入口正文；默认仅输出摘要哈希")
    snap.set_defaults(handler=cmd_snapshot)
    shared = commands.add_parser("verify-shared", help="从明确指定的父共享远端与登记的子远端分别读回")
    shared.add_argument("--parent", required=True)
    shared.add_argument("--id", required=True)
    shared.add_argument("--parent-remote", default="", help="已核实且无凭据的父仓 URL；省略时父侧未配置")
    shared.add_argument("--parent-ref", required=True)
    shared.set_defaults(handler=cmd_verify_shared)
    return cli


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        args = parser().parse_args(argv)
        result = args.handler(args)
    except ProjectError as exc:
        result = {"ok": False, "error": {"code": exc.code, "message": str(exc), **exc.details}}
    except (OSError, ValueError, UnicodeError, subprocess.TimeoutExpired) as exc:
        result = {"ok": False, "error": {"code": "IO_ERROR", "message": redact(exc), **exception_details(exc)}}
    except (TypeError, KeyError, AttributeError) as exc:
        result = {"ok": False, "error": {"code": "INVALID_STRUCTURE", "message": redact(exc)}}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
