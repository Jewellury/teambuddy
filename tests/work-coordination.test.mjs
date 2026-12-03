import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import {
  copyFileSync,
  existsSync,
  mkdirSync,
  mkdtempSync,
  readFileSync,
  rmSync,
  symlinkSync,
  writeFileSync,
} from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import {
  WorkCoordination,
  hookDefinition,
  initialize,
} from "../tools/coordination/work-coordination.mjs";

const hash = (s) => createHash("sha256").update(s).digest("hex");
const tool = fileURLToPath(new URL("../tools/coordination/work-coordination.mjs", import.meta.url));

function fixture(t) {
  const root = mkdtempSync(join(tmpdir(), "thoth-coordination-"));
  t.after(() => {
    assert.ok(
      resolve(root).startsWith(resolve(tmpdir()) + "\\") ||
        resolve(root).startsWith(resolve(tmpdir()) + "/"),
    );
    rmSync(root, { recursive: true, force: true, maxRetries: 3 });
  });
  const peer = join(root, "peer");
  const worker = join(root, "worker");
  const remote = join(root, "shared.git");
  const config = join(root, "local config", "config.json");
  const git = (cwd, ...args) =>
    execFileSync("git", ["-C", cwd, ...args], {
      encoding: "utf8",
      stdio: ["ignore", "pipe", "pipe"],
      timeout: 10000,
    }).trimEnd();
  mkdirSync(peer);
  git(root, "init", "-q", "--bare", "-b", "main", remote);
  git(peer, "init", "-q", "-b", "main");
  const identity = (dir) => {
    git(dir, "config", "user.name", "Coordination fixture");
    git(dir, "config", "user.email", "fixture@example.invalid");
  };
  identity(peer);
  git(peer, "remote", "add", "origin", remote);
  writeFileSync(join(peer, "todo.md"), "# Original work\nTD-079: pending\n");
  writeFileSync(join(peer, "decisions.md"), "# Decisions\nInitial requirement\n");
  git(peer, "add", "todo.md", "decisions.md");
  git(peer, "commit", "-qm", "Initial records");
  git(peer, "push", "-qu", "origin", "main");
  git(root, "clone", "-q", remote, worker);
  identity(worker);
  git(worker, "switch", "-qc", "codex/feature");
  initialize(config, {
    repository: worker,
    remote: "origin",
    branch: "main",
    ledgerPath: "todo.md",
    paths: ["decisions.md"],
  });
  const monitor = () => new WorkCoordination(config);
  const commit = (dir, path, text) => {
    writeFileSync(join(dir, path), text);
    git(dir, "add", "--", path);
    git(dir, "commit", "-qm", "Record the change");
    return git(dir, "rev-parse", "HEAD");
  };
  const publish = (dir) => git(dir, "push", "-q", "origin", "HEAD:main");
  const cli = (...args) =>
    spawnSync(process.execPath, [tool, "--config", config, ...args], { encoding: "utf8" });
  return { root, peer, worker, remote, config, git, monitor, commit, publish, cli };
}

test("discovers remote records on a stale dirty feature branch without moving refs or duplicating observations", (t) => {
  const f = fixture(t);
  const before = f.git(f.worker, "rev-parse", "HEAD");
  const tracking = f.git(f.worker, "rev-parse", "refs/remotes/origin/main");
  writeFileSync(join(f.worker, "work.txt"), "unfinished local work");
  const next = f.commit(f.peer, "todo.md", "# Original work\nTD-079: peer has replied\n");
  f.publish(f.peer);
  const first = f.monitor().check();
  assert.equal(first.availability, "available");
  assert.equal(first.observed, next);
  assert.equal(first.pending.length, 1);
  assert.equal(f.git(f.worker, "rev-parse", "HEAD"), before);
  assert.equal(f.git(f.worker, "rev-parse", "refs/remotes/origin/main"), tracking);
  assert.equal(f.git(f.worker, "branch", "--show-current"), "codex/feature");
  assert.equal(readFileSync(join(f.worker, "work.txt"), "utf8"), "unfinished local work");
  assert.equal(existsSync(join(f.worker, ".git", "FETCH_HEAD")), false);
  assert.equal(f.monitor().check().pending.length, 1);
  const source = f.monitor().read(first.pending[0].id);
  assert.match(source.sourceData, /peer has replied/);
  assert.equal(source.from, before);
  assert.equal(source.to, next);
  f.commit(f.peer, "code.txt", "Unrelated code");
  f.publish(f.peer);
  assert.equal(f.monitor().check().pending.length, 1);
});

test("captures a missed write independently of AI and requires a reasoned disposition", (t) => {
  const f = fixture(t);
  const secretInput = "An ordinary private user instruction whose text must not be retained";
  const { id } = f.monitor().capture("meeting-input-1", hash(secretInput));
  assert.equal(f.monitor().capture("meeting-input-1", hash(secretInput)).id, id);
  assert.equal(f.monitor().check().pendingCount, 1);
  assert.doesNotMatch(readFileSync(`${f.config}.state.json`, "utf8"), /private user instruction/);
  assert.throws(() => f.monitor().resolveEvent(id, "unchanged", ""), /reason/);
  const baseline = f.git(f.worker, "rev-parse", "HEAD");
  assert.throws(
    () => f.monitor().resolveEvent(id, "recorded", "Already done", baseline),
    /after capture/,
  );
  f.monitor().resolveEvent(id, "deferred", "An actual owner decision is still missing");
  assert.equal(f.monitor().check().pendingCount, 1);
  f.monitor().resolveEvent(id, "unchanged", "Discussion did not change an effective requirement");
  assert.equal(f.monitor().check().pendingCount, 0);
});

test("retains a rejected publication candidate and recovers with the same original-record receipt", (t) => {
  const f = fixture(t);
  const { id } = f.monitor().capture("result-1", hash("result"));
  const candidate = f.commit(
    f.worker,
    "todo.md",
    "# Original work\nTD-079: validation completed; source result-1\n",
  );
  f.commit(f.peer, "parallel.txt", "Another worker progressed");
  f.publish(f.peer);
  assert.throws(() => f.publish(f.worker));
  const waiting = f
    .monitor()
    .resolveEvent(id, "recorded", "Result retained in original TD-079", candidate);
  assert.equal(waiting.disposition.kind, "publication_pending");
  assert.equal(waiting.disposition.receipt.candidateReachable, false);
  assert.equal(f.monitor().check().pendingCount, 1);
  f.git(f.worker, "fetch", "-q", "origin", "main");
  f.git(f.worker, "merge", "--no-edit", "origin/main");
  f.publish(f.worker);
  const recovered = f
    .monitor()
    .resolveEvent(id, "recorded", "Result retained in original TD-079", candidate);
  assert.equal(recovered.disposition.kind, "recorded");
  assert.equal(recovered.disposition.receipt.state, "shared_ledger_matches");
  assert.equal(recovered.disposition.candidate, candidate);
  assert.equal(
    f.monitor().resolveEvent(id, "recorded", "Result retained in original TD-079", candidate)
      .disposition.at,
    recovered.disposition.at,
  );
});

test("a later concurrent ledger change remains an inspect-original-item result, not a false publication success", (t) => {
  const f = fixture(t);
  const { id } = f.monitor().capture("input-1", hash("change"));
  const candidate = f.commit(f.worker, "todo.md", "# Original work\nTD-079: first result\n");
  f.publish(f.worker);
  f.git(f.peer, "pull", "-q", "--ff-only");
  f.commit(f.peer, "todo.md", "# Original work\nTD-079: first result\nTD-080: another result\n");
  f.publish(f.peer);
  const outcome = f.monitor().resolveEvent(id, "recorded", "First result saved", candidate);
  assert.equal(outcome.disposition.kind, "publication_pending");
  assert.equal(outcome.disposition.receipt.state, "inspect_original_item");
  assert.equal(outcome.disposition.receipt.candidateReachable, true);
});

test("failed current access withholds cached sources and preserves unresolved work", (t) => {
  const f = fixture(t);
  f.commit(f.peer, "todo.md", "# Original work\nRestricted source content\n");
  f.publish(f.peer);
  const event = f.monitor().check().pending[0];
  f.git(f.worker, "remote", "set-url", "origin", join(f.root, "unavailable.git"));
  const outage = f.monitor().check();
  assert.equal(outage.availability, "unavailable");
  assert.equal(outage.pendingCount, 1);
  assert.deepEqual(outage.pending, []);
  const local = f.monitor().capture("local-offline-input", hash("ordinary local instruction"));
  assert.equal(f.monitor().check().pending[0].id, local.id);
  f.monitor().resolveEvent(local.id, "deferred", "Wait for authorized source access");
  assert.throws(() => f.monitor().read(event.id), /Remote identity changed/);
  const hook = f.monitor().hook({ hook_event_name: "SessionStart", session_id: "test-session" });
  assert.doesNotMatch(JSON.stringify(hook), /Restricted source|todo\.md/);
  f.git(f.worker, "remote", "set-url", "origin", f.remote);
  assert.equal(f.monitor().check().pendingCount, 2);
  assert.match(f.monitor().read(event.id).sourceData, /Restricted source/);
});

test("actual hook subprocess captures inputs, emits bounded context and asks for only one closeout retry", (t) => {
  const f = fixture(t);
  const invoke = (event) => {
    const output = spawnSync(process.execPath, [tool, "--config", f.config, "hook"], {
      input: JSON.stringify({ session_id: "one-worker", ...event }),
      encoding: "utf8",
    });
    assert.equal(output.status, 0);
    return JSON.parse(output.stdout);
  };
  assert.deepEqual(invoke({ hook_event_name: "SessionStart" }), {});
  const offered = invoke({
    hook_event_name: "UserPromptSubmit",
    turn_id: "turn-1",
    prompt: "Move the next check to Wang",
  });
  assert.equal(offered.hookSpecificOutput.hookEventName, "UserPromptSubmit");
  assert.match(offered.hookSpecificOutput.additionalContext, /captured input/);
  assert.doesNotMatch(readFileSync(`${f.config}.state.json`, "utf8"), /Move the next check/);
  assert.deepEqual(invoke({ hook_event_name: "PostToolUse" }), {});
  const stop = invoke({ hook_event_name: "Stop", stop_hook_active: false });
  assert.equal(stop.decision, "block");
  invoke({ hook_event_name: "UserPromptSubmit", turn_id: "continuation", prompt: stop.reason });
  assert.equal(f.monitor().check().pendingCount, 1);
  assert.notEqual(invoke({ hook_event_name: "Stop", stop_hook_active: true }).decision, "block");
  const event = f.monitor().check().pending[0];
  f.monitor().resolveEvent(
    event.id,
    "unchanged",
    "This was an example, not an effective reassignment",
  );
  assert.deepEqual(invoke({ hook_event_name: "Stop", stop_hook_active: false }), {});
  const definition = hookDefinition(f.config);
  assert.equal(Object.keys(definition.hooks).length, 4);
  assert.equal(definition.hooks.Stop[0].hooks[0].type, "command");
  if (process.platform === "win32") {
    const command = definition.hooks.SessionStart[0].hooks[0].commandWindows;
    const executed = spawnSync("cmd.exe", ["/d", "/s", "/c", command], {
      input: JSON.stringify({ hook_event_name: "SessionStart", session_id: "windows-command" }),
      encoding: "utf8",
      windowsHide: true,
    });
    assert.equal(executed.status, 0, executed.stderr);
    assert.deepEqual(JSON.parse(executed.stdout), {});
  }
});

test("offered reminders are not dispositions; resume restores pending context after unchanged polls", (t) => {
  const f = fixture(t);
  f.commit(f.peer, "decisions.md", "# Decisions\nA different next action\n");
  f.publish(f.peer);
  const start = { hook_event_name: "SessionStart", session_id: "resume-worker", source: "resume" };
  const first = f.monitor().hook(start);
  assert.match(first.hookSpecificOutput.additionalContext, /decisions\.md/);
  assert.equal(f.monitor().check().pendingCount, 1);
  const resumed = f.monitor().hook(start);
  assert.match(resumed.hookSpecificOutput.additionalContext, /decisions\.md/);
  const entry = f.monitor().check().pending[0];
  f.monitor().resolveEvent(entry.id, "unchanged", "Already reflected in the authorized local plan");
  assert.deepEqual(f.monitor().hook(start), {});
});

test("configuration changes, simultaneous writers and corrupt state do not erase or falsely complete receipts", (t) => {
  const f = fixture(t);
  f.monitor().capture("pending", hash("known input"));
  const original = readFileSync(`${f.config}.state.json`, "utf8");
  writeFileSync(`${f.config}.lock`, "999999");
  assert.throws(() => f.monitor().check(), /busy/);
  assert.equal(readFileSync(`${f.config}.state.json`, "utf8"), original);
  rmSync(`${f.config}.lock`);
  writeFileSync(`${f.config}.state.json`, "broken");
  assert.throws(() => f.monitor().check());
  assert.equal(readFileSync(`${f.config}.state.json`, "utf8"), "broken");
  writeFileSync(`${f.config}.state.json`, original);
  const modified = JSON.parse(readFileSync(f.config, "utf8"));
  modified.capturePrompts = false;
  writeFileSync(f.config, JSON.stringify(modified));
  assert.throws(() => f.monitor().check(), /Configuration changed/);
  assert.equal(readFileSync(`${f.config}.state.json`, "utf8"), original);
});

test("path traversal and unsupported mutable source kinds are rejected", (t) => {
  const f = fixture(t);
  assert.throws(
    () =>
      initialize(join(f.root, "bad.json"), {
        repository: f.worker,
        remote: "origin",
        branch: "main",
        ledgerPath: "../secret",
        paths: [],
      }),
    /Invalid/,
  );
  f.git(f.peer, "rm", "-q", "decisions.md");
  const blob = f.git(f.peer, "rev-parse", "HEAD:todo.md");
  f.git(f.peer, "update-index", "--add", "--cacheinfo", `120000,${blob},decisions.md`);
  f.git(f.peer, "commit", "-qm", "Synthetic symlink source");
  f.publish(f.peer);
  assert.equal(f.monitor().check().availability, "unavailable");
});

test("CLI outputs an honest unavailable result without leaking remote failures", (t) => {
  const f = fixture(t);
  f.git(f.worker, "remote", "set-url", "origin", join(f.root, "secret-unavailable.git"));
  const result = f.cli("check");
  assert.equal(result.status, 1);
  assert.equal(JSON.parse(result.stdout).availability, "unavailable");
  assert.doesNotMatch(result.stdout + result.stderr, /secret-unavailable/);
});

test("repository and CLI entry paths work through a directory alias", (t) => {
  const f = fixture(t);
  const alias = join(f.root, "alias");
  symlinkSync(f.worker, alias, process.platform === "win32" ? "junction" : "dir");
  const config = join(f.root, "alias-config.json");
  initialize(config, {
    repository: alias,
    remote: "origin",
    branch: "main",
    ledgerPath: "todo.md",
    paths: [],
  });
  assert.equal(new WorkCoordination(config).check().availability, "available");
  mkdirSync(join(f.worker, "scripts"));
  assert.throws(
    () =>
      initialize(join(f.root, "wrong-root.json"), {
        repository: join(f.worker, "scripts"),
        remote: "origin",
        branch: "main",
        ledgerPath: "todo.md",
        paths: [],
      }),
    /Use the repository root/,
  );
  for (const file of ["work-coordination.mjs", "read-work-receipt.mjs"]) {
    copyFileSync(
      new URL("../tools/coordination/" + file, import.meta.url),
      join(f.worker, "scripts", file),
    );
  }
  const run = (file, args) =>
    spawnSync(process.execPath, [join(alias, "scripts", file), ...args], { encoding: "utf8" });
  const observed = run("work-coordination.mjs", ["--config", config, "check"]);
  assert.equal(observed.status, 0, observed.stderr);
  assert.equal(JSON.parse(observed.stdout).availability, "available");
  const receipt = run("read-work-receipt.mjs", []);
  assert.equal(receipt.status, 1, receipt.stderr);
  assert.equal(JSON.parse(receipt.stdout).state, "invalid_candidate");
  const imported = spawnSync(process.execPath, ["--input-type=module", "-"], {
    encoding: "utf8",
    input: `import ${JSON.stringify(new URL("../tools/coordination/work-coordination.mjs", import.meta.url).href)}; import ${JSON.stringify(new URL("../tools/coordination/read-work-receipt.mjs", import.meta.url).href)}; console.log("imported");`,
  });
  assert.equal(imported.status, 0, imported.stderr);
  assert.equal(imported.stdout.trim(), "imported");
});
