// SPDX-License-Identifier: AGPL-3.0-or-later
import { readFileSync } from "node:fs";
import { applyBackboneReviewCommand, evaluateBackboneReview, teamWorkBackboneInput } from "./review.mjs";

try {
  if (Number.parseInt(process.versions.node, 10) < 20)
    throw Object.assign(new Error("Backbone review requires Node 20 or newer."), { code: "backbone_runtime" });
  const { work, structure, workPath, record, command } = JSON.parse(readFileSync(0, "utf8"));
  if (structure?.schema !== "thoth-collaboration-structure/v1" || structure.projectId !== work.project_id)
    throw new TypeError("Expected the original v1 structure for this project.");
  const input = teamWorkBackboneInput(work, structure, { workPath });
  const options = { phaseCoverage: "known" };
  const output = command ? applyBackboneReviewCommand(input, record, command, options) : evaluateBackboneReview(input, record, options);
  process.stdout.write(JSON.stringify(output));
} catch (error) {
  process.stdout.write(JSON.stringify({ code: error.code ?? "backbone_input", error: error.message }));
  process.exitCode = 2;
}
