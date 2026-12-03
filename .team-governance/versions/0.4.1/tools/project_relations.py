"""Check the unique parent relationship record; never read child repositories."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import stat
import subprocess
from pathlib import Path

MAX_BYTES = 4 * 1024 * 1024
KINDS = {"depends_on", "contributes_to", "needs_decision", "feedback_for"}
COMMIT = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})\Z")


class Invalid(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def shape(value, required, optional, at):
    require(isinstance(value, dict), at + ": expected object")
    require(set(required) <= value.keys(), at + ": missing field")
    require(value.keys() <= set(required) | set(optional), at + ": unknown field")


def text(value, at, maximum=160):
    require(isinstance(value, str) and 0 < len(value) <= maximum and value.strip() == value,
            at + ": expected bounded nonempty text")
    return value


def safe_path(value):
    text(value, "evidence path", 500)
    require("\\" not in value and ":" not in value and all(ord(char) >= 32 for char in value),
            "evidence path: unsafe characters")
    require(len(value.split("/")) <= 20, "evidence path: too many segments")
    require(all(part not in ("", ".", "..") and part.lower() != ".git"
                for part in value.split("/")), "evidence path: unsafe segment")
    return value


def validate(registry, record):
    require(isinstance(registry, dict) and registry.get("schema") == "team-projects/v2",
            "PROJECTS: unsupported schema")
    parent = text(registry.get("parent_project_id"), "parent project")
    projects = registry.get("projects")
    require(isinstance(projects, list), "PROJECTS: expected projects")
    known = {parent}
    folded = {parent.casefold()}
    for project in projects:
        require(isinstance(project, dict), "PROJECTS: invalid project")
        identity = text(project.get("project_id"), "registered project")
        require(identity.casefold() not in folded, "PROJECTS: duplicate identity")
        folded.add(identity.casefold())
        known.add(identity)
    shape(record, ("schema", "projectId", "relations"), (), "relations")
    require(record["schema"] == "team-project-relations/v1", "relations: unsupported schema")
    require(record["projectId"] == parent, "relations: authority must be parent_project_id")
    relations = record["relations"]
    require(isinstance(relations, list) and len(relations) <= 1000,
            "relations: expected at most 1000 entries")
    ids, edges = set(), set()

    def endpoint(value):
        shape(value, ("projectId",), ("itemId",), "endpoint")
        require(value["projectId"] in known, "endpoint: project not registered with exact spelling")
        if "itemId" in value:
            text(value["itemId"], "endpoint item")
        return value["projectId"], value.get("itemId")

    for relation in relations:
        shape(relation, ("id", "from", "to", "kind", "status", "statement", "evidenceRefs"),
              ("claim", "claimantProjectId"), "relation")
        identity = text(relation["id"], "relation id")
        require(identity not in ids, "relation: duplicate id " + identity)
        ids.add(identity)
        source, target = endpoint(relation["from"]), endpoint(relation["to"])
        require(source[0] != target[0], "relation: internal relations belong in child source")
        require(relation["kind"] in KINDS, "relation: unknown kind")
        require(relation["status"] in {"recorded", "proposed"}, "relation: unknown status")
        text(relation["statement"], "statement", 4000)
        require(("claim" in relation) == ("claimantProjectId" in relation),
                "relation: claim and claimant must appear together")
        claimant = relation.get("claimantProjectId")
        if "claimantProjectId" in relation:
            text(claimant, "claimant project")
            require(relation["claim"] in {"need", "commitment"}, "relation: invalid claim")
            require(claimant in {source[0], target[0]}, "relation: claimant must be an endpoint")
        refs = relation["evidenceRefs"]
        require(isinstance(refs, list) and 1 <= len(refs) <= 8, "relation: expected 1..8 references")
        for ref in refs:
            shape(ref, ("projectId", "commit", "path"), ("itemId",), "reference")
            require(ref["projectId"] in known, "reference: project not registered")
            require(isinstance(ref["commit"], str) and COMMIT.fullmatch(ref["commit"]),
                    "reference: expected fixed commit")
            safe_path(ref["path"])
            if "itemId" in ref:
                text(ref["itemId"], "reference item")
        require(claimant is None or any(ref["projectId"] == claimant for ref in refs),
                "relation: claimant needs its own source reference")
        edge = (source, target, relation["kind"], relation.get("claim"), claimant)
        require(edge not in edges, "relation: duplicate endpoints/type/claim; revise existing id")
        edges.add(edge)
    return {"projectId": parent, "relations": len(relations), "registeredProjects": len(known)}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "JSON: duplicate key " + key)
        result[key] = value
    return result


def read_document(repo, name, revision):
    if revision:
        spec = revision + ":" + name
        def git(*args):
            return subprocess.run(["git", "-C", str(repo), *args], check=True,
                                  capture_output=True).stdout
        mode = git("ls-tree", revision, "--", name).split(maxsplit=1)
        require(mode and mode[0] in {b"100644", b"100755"}, name + ": not an ordinary Git file")
        size = int(git("cat-file", "-s", spec))
        require(size <= MAX_BYTES, name + ": too large")
        data = git("cat-file", "blob", spec)
    else:
        path = repo / name
        metadata = path.lstat()
        require(stat.S_ISREG(metadata.st_mode) and not path.is_symlink()
                and not getattr(metadata, "st_file_attributes", 0) & 0x400,
                name + ": not an ordinary file")
        require(metadata.st_size <= MAX_BYTES, name + ": too large")
        data = path.read_bytes()
    require(len(data) <= MAX_BYTES, name + ": too large")
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique_object), hashlib.sha256(data).hexdigest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check"])
    parser.add_argument("--repo", required=True)
    parser.add_argument("--ref", help="Full Git commit; omitted means current working files")
    args = parser.parse_args(argv)
    try:
        require(args.ref is None or COMMIT.fullmatch(args.ref), "--ref requires a full commit")
        repo = Path(args.repo).resolve(strict=True)
        require(repo.is_dir(), "repo must be a directory")
        documents = {name: read_document(repo, name, args.ref)
                     for name in ("PROJECTS.json", "PROJECT_RELATIONS.json")}
        result = validate(documents["PROJECTS.json"][0], documents["PROJECT_RELATIONS.json"][0])
        print(json.dumps({"status": "checked_with_unknowns", **result,
                          "scope": "commit" if args.ref else "worktree", "commit": args.ref,
                          "sha256": {key: value[1] for key, value in documents.items()},
                          "unverified": ["relationship meaning", "referenced contents",
                                         "permissions", "remote sharing", "served revision"]},
                         ensure_ascii=False))
        return 0
    except (Invalid, OSError, ValueError, TypeError, subprocess.CalledProcessError) as error:
        message = error.stderr.decode("utf-8", errors="replace") if isinstance(
            error, subprocess.CalledProcessError) else str(error)
        print(json.dumps({"status": "invalid", "message": message}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
