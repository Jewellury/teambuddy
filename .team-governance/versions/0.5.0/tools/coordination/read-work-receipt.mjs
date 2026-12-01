import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { existsSync, realpathSync } from "node:fs";

// The observation names a fixed, externally advertised ref. It neither pushes nor updates branches.
export function readWorkReceipt({ cwd, candidate, remote, branch, ledgerPath }) {
  function git(...args) {
    return execFileSync("git", args, {
      cwd,
      env: { ...process.env, GIT_TERMINAL_PROMPT: "0", GIT_NO_REPLACE_OBJECTS: "1" },
      encoding: "utf8",
      stdio: ["ignore", "pipe", "pipe"],
      timeout: 30000,
    }).trim();
  }

  function exists(object) {
    try {
      git("cat-file", "-e", object);
      return true;
    } catch {
      return false;
    }
  }

  const receipt = { candidate, remote, branch };
  let state = "invalid_candidate";
  try {
    if (
      !/^(?:[a-f\d]{40}|[a-f\d]{64})$/.test(candidate) ||
      !git("remote").split("\n").includes(remote) ||
      remote.startsWith("-")
    )
      throw new Error(
        "Usage: work:receipt -- <full candidate commit> <configured remote> <branch>",
      );
    if (branch.startsWith("-")) throw new Error("Invalid branch");
    const ref = `refs/heads/${branch}`;
    git("check-ref-format", ref);
    if (git("cat-file", "-t", candidate) !== "commit") throw new Error("Expected a commit");
    const path = ledgerPath ?? `${git("rev-parse", "--show-prefix")}.agent-os/todo.md`;
    if (
      path.startsWith("/") ||
      path.includes("\\") ||
      path.split("/").some((part) => !part || part === ".." || part === ".") ||
      path.includes(":")
    )
      throw new Error("Expected a repository-relative ledger path");
    receipt.path = path;
    receipt.localBlob = git("rev-parse", "--verify", `${candidate}:${path}`);
    if (git("cat-file", "-t", receipt.localBlob) !== "blob")
      throw new Error("Expected a TODO file");
    const parent = `${candidate}^:${path}`;
    if (exists(parent) && git("rev-parse", "--verify", parent) === receipt.localBlob)
      throw new Error("Use the commit which changed the original TODO");

    state = "shared_unknown";
    const advertised = git("ls-remote", "--refs", remote, ref);
    const [commit, name] = advertised.split("\t");
    if (!/^(?:[a-f\d]{40}|[a-f\d]{64})$/.test(commit) || name !== ref)
      throw new Error("No matching remote head observed");
    receipt.observedCommit = commit;
    if (!exists(`${commit}^{commit}`))
      git(
        "fetch",
        "--no-tags",
        "--no-recurse-submodules",
        "--no-write-fetch-head",
        "--refmap=",
        remote,
        commit,
      );
    try {
      git("merge-base", "--is-ancestor", candidate, commit);
      receipt.candidateReachable = true;
    } catch (error) {
      if (error.status !== 1) throw error;
      receipt.candidateReachable = false;
    }
    if (!exists(`${commit}:${path}`))
      throw new Error("Original TODO unavailable at observed commit");
    receipt.sharedBlob = git("rev-parse", "--verify", `${commit}:${path}`);
    state =
      receipt.localBlob === receipt.sharedBlob ? "shared_ledger_matches" : "inspect_original_item";
  } catch (error) {
    receipt.error = String(error.message).split("\n")[0];
  }
  return { state, ...receipt };
}

export function runReceipt(args = process.argv.slice(2), cwd = process.cwd()) {
  const [candidate, remote, branch, ledgerPath] = args;
  const receipt =
    args.length >= 3 && args.length <= 4
      ? readWorkReceipt({ cwd, candidate, remote, branch, ledgerPath })
      : {
          state: "invalid_candidate",
          error: "Expected candidate, remote, branch and optional ledger path",
        };
  console.log(JSON.stringify(receipt));
  process.exitCode = receipt.state === "shared_ledger_matches" ? 0 : 1;
}
if (
  process.argv[1] &&
  existsSync(process.argv[1]) &&
  realpathSync(process.argv[1]) === realpathSync(fileURLToPath(import.meta.url))
)
  runReceipt();
