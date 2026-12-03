"""Real parent-record validation and isolated Git delivery checks."""
import copy
import importlib.util
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("project_relations", ROOT / "tools/project_relations.py")
TOOL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TOOL)


class RelationsTest(unittest.TestCase):
    def setUp(self):
        self.registry = json.loads((ROOT / "PROJECTS.json").read_text(encoding="utf-8"))
        self.record = json.loads((ROOT / "PROJECT_RELATIONS.json").read_text(encoding="utf-8"))

    def invalid(self, record):
        with self.assertRaises(TOOL.Invalid):
            TOOL.validate(self.registry, record)

    def test_real_parent_keeps_two_original_need_ids(self):
        result = TOOL.validate(self.registry, self.record)
        self.assertEqual(result["projectId"], self.registry["parent_project_id"])
        ids = {row["id"] for row in self.record["relations"]}
        self.assertTrue({"map-needs-shared-blueprint", "coordination-needs-real-handoff"} <= ids)

    def test_parent_identity_and_foreign_unknown_project_rejected(self):
        changed = copy.deepcopy(self.record)
        changed["projectId"] = "thoth-dev"
        self.invalid(changed)
        changed = copy.deepcopy(self.record)
        changed["relations"][0]["to"]["projectId"] = "not-registered"
        self.invalid(changed)

    def test_duplicate_edge_with_new_id_rejected(self):
        duplicate = copy.deepcopy(self.record["relations"][0])
        duplicate["id"] = "another-id"
        self.record["relations"].append(duplicate)
        self.invalid(self.record)

    def test_need_and_commitment_are_separate_claims(self):
        second = copy.deepcopy(self.record["relations"][0])
        second["id"] = "fixture-only-commitment"
        second["claim"] = "commitment"
        self.record["relations"].append(second)
        self.assertEqual(TOOL.validate(self.registry, self.record)["relations"],
                         len(self.record["relations"]))

    def test_claimant_requires_own_evidence(self):
        self.record["relations"][1]["claimantProjectId"] = "fofrelay"
        self.invalid(self.record)

    def test_null_claim_fields_are_not_omitted_fields(self):
        for claim in ("need", None):
            with self.subTest(claim=claim):
                changed = copy.deepcopy(self.record)
                changed["relations"][0]["claimantProjectId"] = None
                changed["relations"][0]["claim"] = claim
                self.invalid(changed)

    def test_internal_edges_and_unknown_fields_rejected(self):
        changed = copy.deepcopy(self.record)
        changed["relations"][0]["to"]["projectId"] = changed["relations"][0]["from"]["projectId"]
        self.invalid(changed)
        changed = copy.deepcopy(self.record)
        changed["relations"][0]["approved"] = True
        self.invalid(changed)

    def test_unsafe_paths_and_moving_refs_rejected(self):
        self.assertEqual(TOOL.safe_path("/".join(["a"] * 20)), "/".join(["a"] * 20))
        for path in ["../outside", "/absolute", "a/../b", ".git/config", "a\\b",
                     "https://host/path", "C:/file", "a//b", "docs/a\nb.md", "docs/a\tb.md",
                     "/".join(["a"] * 21)]:
            with self.subTest(path=path):
                changed = copy.deepcopy(self.record)
                changed["relations"][0]["evidenceRefs"][0]["path"] = path
                self.invalid(changed)
        self.record["relations"][0]["evidenceRefs"][0]["commit"] = "refs/heads/main"
        self.invalid(self.record)

    def test_fixed_git_read_does_not_follow_changed_worktree(self):
        with tempfile.TemporaryDirectory(prefix="relations-") as directory:
            repo = Path(directory)
            subprocess.run(["git", "init", "-q", str(repo)], check=True)
            for name, value in [("PROJECTS.json", self.registry),
                                ("PROJECT_RELATIONS.json", self.record)]:
                (repo / name).write_text(json.dumps(value), encoding="utf-8")
            subprocess.run(["git", "-C", str(repo), "add", "--",
                            "PROJECTS.json", "PROJECT_RELATIONS.json"], check=True)
            subprocess.run(["git", "-C", str(repo), "-c", "user.name=Fixture",
                            "-c", "user.email=fixture@example.invalid",
                            "commit", "-qm", "fixture"], check=True)
            ref = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"],
                                          text=True).strip()
            (repo / "PROJECT_RELATIONS.json").write_text("{}", encoding="utf-8")
            pinned, _ = TOOL.read_document(repo, "PROJECT_RELATIONS.json", ref)
            self.assertEqual(pinned, self.record)
            local, _ = TOOL.read_document(repo, "PROJECT_RELATIONS.json", None)
            self.invalid(local)

    def test_duplicate_json_keys_rejected(self):
        with self.assertRaises(TOOL.Invalid):
            json.loads('{"id":"one","id":"two"}', object_pairs_hook=TOOL.unique_object)


if __name__ == "__main__":
    unittest.main()
