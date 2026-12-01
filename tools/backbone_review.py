#!/usr/bin/env python3
"""Review the original project backbone; write only the explicitly configured review record."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

sys.dont_write_bytecode = True
MAX_REVIEW_BYTES = 512 * 1024

def config(profile, api):
    if "backbone_review" not in profile:
        return None
    value = profile["backbone_review"]
    api.need(isinstance(value, dict) and set(value) == {"structure", "record"},
             "backbone_profile", "backbone_review requires distinct structure and record paths")
    structure = api.relative(value["structure"])
    record = api.relative(value["record"])
    work = profile["entries"].get("work")
    api.need(work and len({path.casefold() for path in (structure, record, work)}) == 3,
             "backbone_profile", "Review requires distinct work, structure and record paths")
    api.need(record.casefold() not in {path.casefold() for path in profile["entries"].values()},
             "backbone_profile", "The review record must not replace a registered project entry")
    return {"structure": structure, "record": record, "work": work}


def sources(root, project_id, configured, api, tree=None):
    def read(name, optional=False):
        if tree is None:
            if optional and not os.path.lexists(api.safe(root, name)):
                return None, None
            raw = api.read_bytes(root, name)
        else:
            item = tree.get(name)
            if optional and item is None:
                return None, None
            api.need(item is not None, "backbone_missing_source", "Missing review input from delivery: " + name)
            raw = api.blob(root, item)
        if optional:
            api.need(len(raw) <= MAX_REVIEW_BYTES, "backbone_record_size",
                     "Review record exceeds the 512 KiB source limit")
        try:
            parsed = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique_object)
        except (ValueError, UnicodeDecodeError) as exc:
            raise api.CheckError("backbone_invalid_json", "Invalid review input JSON: " + name) from exc
        api.need(isinstance(parsed, dict), "backbone_invalid_json", "Expected an object: " + name)
        return parsed, api.digest(raw)

    work, work_digest = read(configured["work"])
    api.need(work.get("schema") == "team-work/v1",
             "backbone_unsupported_work", "Local phase and item scope unavailable for this work format; use the registered Reader")
    api.need(work.get("project_id") == project_id, "backbone_project", "The work input belongs to another project")
    structure, structure_digest = read(configured["structure"])
    record, record_digest = read(configured["record"], optional=True)
    return ({"work": work, "structure": structure, "workPath": configured["work"], "record": record},
            (work_digest, structure_digest, record_digest))


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON keys")
    return obj


def resolve_node(root, api):
    # Resolve before CreateProcess can search the checkout or current directory.
    cwd = Path.cwd().resolve()
    binary = "node.exe" if os.name == "nt" else "node"
    for entry in os.get_exec_path():
        directory = Path(entry)
        if not directory.is_absolute():
            continue
        try:
            directory = directory.resolve(strict=True)
            if directory == cwd or directory.is_relative_to(root):
                continue
            resolved = (directory / binary).resolve(strict=True)
            if (resolved.parent != cwd and not resolved.is_relative_to(root) and
                    os.path.isfile(resolved) and os.access(resolved, os.X_OK)):
                return resolved
        except (OSError, RuntimeError):
            continue
    raise api.CheckError("backbone_runtime", "Node 20+ must be available on an absolute PATH outside the checkout and current directory")


def evaluate(root, payload, api):
    runtime = Path(__file__).with_name("backbone-review") / "local.mjs"
    node = resolve_node(root, api)
    try:
        result = subprocess.run([os.fspath(node), os.fspath(runtime)], input=api.encoded(payload),
                                capture_output=True, timeout=20, check=False)
        parsed = json.loads(result.stdout.decode("utf-8"))
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        raise api.CheckError("backbone_runtime", "The checked-out method requires an available Node 20+ runtime") from exc
    api.need(result.returncode == 0, parsed.get("code", "backbone_input"),
             parsed.get("error", "Backbone review input is unavailable"))
    return parsed


def inspect(root, profile, api, tree=None):
    configured = config(profile, api)
    if configured is None:
        return {
            "schema": "team-backbone-review-result/v1", "projectId": profile["project_id"], "state": "unconfigured",
            "fingerprint": None, "basis": None, "findings": [],
            "coverage": {"source": "unconfigured", "items": "registered_scope", "phase": "unknown", "goal": "unknown"},
        }
    payload, _ = sources(root, profile["project_id"], configured, api, tree)
    return evaluate(root, payload, api)


def change(root, profile_name, profile, args, api):
    configured = config(profile, api)
    api.need(configured is not None, "backbone_unconfigured", "Configure review paths in this project's explicit profile")
    api.need(configured["record"].casefold() != profile_name.casefold(),
             "backbone_profile", "A review record may not replace the project profile")
    base = api.cache_dir(root, profile_name)
    with api.writer_lock(root, base):
        payload, observed = sources(root, profile["project_id"], configured, api)
        command = {"kind": args.command, "expected": args.expected}
        if args.command == "request":
            command["request"] = {"id": args.id, "kind": args.kind, "evidence": args.evidence}
        else:
            command.update(reason=args.reason, evidence=args.evidence, recordedBy=args.recorded_by,
                           responsibleHuman=args.responsible_human)
            if args.command == "record":
                command["resolution"] = args.resolution
                if args.follow_up is not None:
                    command["followUp"] = args.follow_up
                if args.revisit_after is not None:
                    command["revisitAfter"] = args.revisit_after
        outcome = evaluate(root, {**payload, "command": command}, api)
        if outcome["changed"]:
            _, current_sources = sources(root, profile["project_id"], configured, api)
            api.need(current_sources == observed and api.load_profile(root, profile_name) == profile,
                     "backbone_stale", "Source files or profile changed during the review; no record written")
            encoded = api.encoded(outcome["record"])
            api.need(len(encoded) <= MAX_REVIEW_BYTES, "backbone_record_size",
                     "Review record exceeds the 512 KiB source limit")
            api.atomic(root, configured["record"], encoded)
        return {"written": outcome["changed"], **outcome["result"]}


def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    for name in ("check", "baseline", "request", "record"):
        command = commands.add_parser(name)
        command.add_argument("--repo", required=True)
        command.add_argument("--profile", required=True)
        if name == "check":
            mode = command.add_mutually_exclusive_group()
            mode.add_argument("--index", action="store_true", help="Inspect the actual staged files")
            mode.add_argument("--commit", help="Inspect a full commit SHA")
            continue
        command.add_argument("--expected", required=True, help="Current result.fingerprint from check (source and review record)")
        command.add_argument("--evidence", required=True, action="append" if name != "request" else "store")
        if name == "request":
            command.add_argument("--id", required=True)
            command.add_argument("--kind", required=True, choices=("goal", "change", "acceptance", "blocked", "handoff", "stage"))
            continue
        command.add_argument("--reason", required=True)
        command.add_argument("--recorded-by", required=True)
        responsibility = command.add_mutually_exclusive_group(required=True)
        responsibility.add_argument("--responsible-human")
        responsibility.add_argument("--responsibility-unassigned", action="store_true")
        if name == "record":
            command.add_argument("--resolution", required=True, choices=("unchanged", "updated", "deferred"))
            command.add_argument("--follow-up")
            command.add_argument("--revisit-after", help="Optional UTC ISO-8601 time")
    return cli


def main(argv=None):
    sys.path.insert(0, os.fspath(Path(__file__).resolve().parent))
    import project_check as api
    args = parser().parse_args(argv)
    try:
        root = api.repository(args.repo)
        name = api.relative(args.profile)
        if args.command == "check":
            tree = None
            if args.commit:
                tree = api.commit_tree(root, args.commit)[1]
            if args.index:
                tree = api.index_tree(root)
            if tree is None:
                profile = api.load_profile(root, name)
            else:
                api.need(name in tree, "backbone_profile", "Profile is missing from the selected Git object")
                actual = json.loads(api.blob(root, tree[name]).decode("utf-8-sig"), object_pairs_hook=unique_object)
                profile = api.validate_profile(name, actual)
            result = inspect(root, profile, api, tree)
        else:
            result = change(root, name, api.load_profile(root, name), args, api)
    except (api.CheckError, OSError, ValueError, TypeError, KeyError) as error:
        result = {"state": "invalid", "code": getattr(error, "code", "backbone_error"), "message": str(error)}
    print(json.dumps(result, ensure_ascii=True))
    return 2 if result["state"] == "invalid" else 0


if __name__ == "__main__":
    sys.exit(main())
