import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { copyFileSync, mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";

test("observes the configured destination and the original TODO independently of other files", (t) => {
  const root = mkdtempSync(join(tmpdir(), "thoth-work-receipt-"));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const repo = join(root, "project");
  const target = join(root, "shared.git");
  const project = join(repo, "source", "thoth");
  const ledger = join(project, ".agent-os", "todo.md");
  const run = (...args) =>
    execFileSync("git", ["-C", repo, ...args], {
      encoding: "utf8",
      stdio: ["ignore", "pipe", "pipe"],
    }).trim();
  const tool = join(project, "scripts", "read-work-receipt.mjs");
  const observe = (candidate, branch = "main") => {
    const result = spawnSync(process.execPath, [tool, candidate, "origin", branch], {
      encoding: "utf8",
      cwd: project,
    });
    const receipt = JSON.parse(result.stdout);
    assert.equal(result.status, receipt.state === "shared_ledger_matches" ? 0 : 1);
    return receipt;
  };
  mkdirSync(join(project, ".agent-os"), { recursive: true });
  mkdirSync(join(project, "scripts"));
  copyFileSync(new URL("../tools/coordination/read-work-receipt.mjs", import.meta.url), tool);
  run("init", "-q", "-b", "main");
  run("config", "user.name", "Fixture writer");
  run("config", "user.email", "fixture@example.invalid");
  run("init", "-q", "--bare", "-b", "main", target);
  run("remote", "add", "origin", target);
  writeFileSync(ledger, "# Original TODOs\nAn unresolved receipt.\n");
  run("add", "source");
  run("commit", "-qm", "Original state");
  run("push", "-qu", "origin", "main");

  writeFileSync(ledger, "# Original TODOs\nEvidence arrived.\n");
  run("commit", "-qam", "Keep the result in the original item");
  const candidate = run("rev-parse", "HEAD");
  const pending = observe(candidate);
  assert.equal(pending.state, "inspect_original_item");
  assert.equal(pending.candidateReachable, false);
  assert.notEqual(pending.localBlob, pending.sharedBlob);
  assert.equal(observe(candidate, "missing-branch").state, "shared_unknown");

  run("push", "-q", "origin", "main");
  const shared = observe(candidate);
  assert.equal(shared.state, "shared_ledger_matches");
  assert.equal(shared.candidateReachable, true);
  assert.equal(shared.observedCommit, candidate);
  writeFileSync(join(repo, "delivery.txt"), "Independently delivered.\n");
  run("add", "delivery.txt");
  run("commit", "-qm", "A delivery with no change to the original item");
  const delivery = run("rev-parse", "HEAD");
  assert.equal(observe(delivery).state, "invalid_candidate");
  run("push", "-q", "origin", "main");
  assert.equal(observe(candidate).state, "shared_ledger_matches");
  run("revert", "--no-edit", candidate);
  run("push", "-q", "origin", "main");
  const reverted = observe(candidate);
  assert.equal(reverted.state, "inspect_original_item");
  assert.equal(reverted.candidateReachable, true);
  assert.notEqual(reverted.localBlob, reverted.sharedBlob);
  const peer = join(root, "peer");
  run("clone", "-q", target, peer);
  const foreign = (...args) =>
    execFileSync("git", ["-C", peer, ...args], { encoding: "utf8" }).trim();
  foreign("config", "user.name", "Peer");
  foreign("config", "user.email", "peer@example.invalid");
  writeFileSync(
    join(peer, "source", "thoth", ".agent-os", "todo.md"),
    "Independent peer observation.\n",
  );
  foreign("commit", "-qam", "Keep the peer contribution");
  foreign("push", "-q", "origin", "main");
  const tracking = run("rev-parse", "origin/main");
  const observedPeer = observe(candidate);
  assert.equal(observedPeer.observedCommit, foreign("rev-parse", "HEAD"));
  assert.equal(observedPeer.state, "inspect_original_item");
  assert.equal(run("rev-parse", "origin/main"), tracking);
  run("remote", "set-url", "origin", join(root, "unavailable.git"));
  assert.equal(observe(candidate).state, "shared_unknown");
});
