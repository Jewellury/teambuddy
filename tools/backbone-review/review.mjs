// SPDX-License-Identifier: AGPL-3.0-or-later
import { createHash } from "node:crypto";

const HEX = /^[a-f0-9]{64}$/;
const PHASES = new Set(["goal", "change", "acceptance", "blocked", "handoff", "stage"]);
const INACTIVE = new Set(["unknown", "accepted", "archived", "cancelled", "canceled", "closed", "completed", "done", "resolved", "stopped"]);
const CLOSED = new Set([...INACTIVE].filter((status) => status !== "unknown").concat(["verified", "abandoned", "superseded", "withdrawn"]));
const RELATION_KINDS = new Set(["contains", "contributes_to", "depends_on", "needs_decision"]);
const RESOLUTIONS = new Set(["baseline", "unchanged", "updated", "deferred"]);
const object = (value) => value !== null && typeof value === "object" && !Array.isArray(value);
const text = (value) => typeof value === "string" && value.trim().length > 0;
const reviewText = (value) => text(value) && value.length <= 4000;
const identifier = (value) => text(value) && value.length <= 160;
const only = (value, fields) => object(value) && Object.keys(value).every((key) => fields.includes(key));
const sourcePath = (value) => text(value) && value.length <= 500 && !/[\\:\x00-\x1f]/.test(value) &&
  value.split("/").length <= 20 && value.split("/").every((part) => part && ![".", "..", ".git"].includes(part.toLowerCase()));
const strings = (value, test = identifier) => Array.isArray(value) && value.every(test) && new Set(value).size === value.length;
const sha = (value) => createHash("sha256").update(JSON.stringify(value)).digest("hex");
const stable = (value) => Array.isArray(value) ? value.map(stable) : object(value)
  ? Object.fromEntries(Object.keys(value).sort().map((key) => [key, stable(value[key])])) : value;
const normalized = (value) => value.trim().replace(/\r\n?/g, "\n");
const isoTime = (value) =>
  typeof value === "string" &&
  /^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,3})?Z$/.test(value) &&
  Number.isFinite(Date.parse(value)) &&
  new Date(value).toISOString().replace(/\.\d{3}Z$/, "Z") === value.replace(/\.\d{1,3}Z$/, "Z");

function demand(condition, message) {
  if (!condition) throw new TypeError(message);
}

function orderedById(values) {
  return values.sort((a, b) => a.id < b.id ? -1 : a.id > b.id ? 1 : 0);
}

function distinct(values, name) {
  demand(values.length === new Set(values.map(({ id }) => id)).size, `Duplicate ${name} IDs.`);
  return orderedById(values);
}

function endpoint(value) {
  demand(only(value, ["projectId", "itemId"]) && identifier(value.projectId) && (value.itemId === undefined || identifier(value.itemId)),
    "Invalid relation endpoint.");
  return { projectId: value.projectId, itemId: value.itemId ?? null };
}

function structureOf(input) {
  const value = input.structure;
  demand(object(value) && Array.isArray(value.relations), "Expected original structure and an array of relations.");
  demand(value.schema === undefined || value.schema === "thoth-collaboration-structure/v1", "Unknown original structure schema.");
  demand(value.projectId === undefined || value.projectId === input.projectId, "Original structure belongs to another project.");
  const raw = value.schema === "thoth-collaboration-structure/v1";
  if (raw) {
    demand(only(value, ["schema", "projectId", "currentFocus", "backbone", "itemRequirements", "relations"]) &&
      value.projectId === input.projectId && value.relations.length <= 1000 &&
      (value.currentFocus === undefined || (text(value.currentFocus) && value.currentFocus.length <= 4000)),
    "Invalid original v1 structure.");
  }
  const backbone = value.backbone;
  if (backbone !== undefined) {
    demand(only(backbone, ["mode", "itemIds"]) && ["exploring", "defined"].includes(backbone.mode) &&
      strings(backbone.itemIds) && backbone.itemIds.length <= 200 &&
      (backbone.mode === "exploring" || backbone.itemIds.length > 0), "Invalid backbone.");
  }
  const pins = value.itemRequirements === undefined ? [] : value.itemRequirements;
  demand(Array.isArray(pins) && pins.length <= 200, "Invalid requirement locators.");
  const itemRequirements = distinct(pins.map((value) => {
    const { itemId, requirementsRef: ref } = value ?? {};
    demand(only(value, ["itemId", "requirementsRef"]) && identifier(itemId) &&
      only(ref, ["projectId", "commit", "path"]) && identifier(ref.projectId) &&
      typeof ref.commit === "string" && /^(?:[a-f0-9]{40}|[a-f0-9]{64})$/.test(ref.commit) && sourcePath(ref.path),
    "Invalid requirement locator.");
    return { id: itemId, projectId: ref.projectId, commit: ref.commit, path: ref.path };
  }), "requirement locator");
  const relations = distinct(value.relations.map((r) => {
    demand(only(r, ["id", "kind", "status", "from", "to", "statement", "claim"]) &&
      identifier(r.id) && RELATION_KINDS.has(r.kind) && ["recorded", "proposed"].includes(r.status) &&
      ((!raw && r.statement === undefined) || (text(r.statement) && r.statement.trim().length <= 4000)) &&
      (r.claim === undefined || ["need", "commitment"].includes(r.claim)), "Invalid relation.");
    const from = endpoint(r.from);
    const to = endpoint(r.to);
    demand(!r.claim || from.projectId === input.projectId, "A recorded claim must come from the source project.");
    if (raw && r.kind === "contains" && r.status === "proposed")
      demand([from, to].every((address) => address.projectId === input.projectId && address.itemId !== null),
        "A proposed containment still requires two local item addresses.");
    return { id: r.id, kind: r.kind, status: r.status, from, to,
      statement: r.statement === undefined ? null : normalized(r.statement), claim: r.claim ?? null };
  }), "relation");
  return { backbone: backbone ? { mode: backbone.mode, itemIds: [...backbone.itemIds] } : null, relations, itemRequirements };
}

function phaseOf(event) {
  demand(object(event) && identifier(event.id) && PHASES.has(event.kind) && text(event.evidence),
    "Invalid explicit phase event.");
  return { id: event.id, kind: event.kind, evidence: normalized(event.evidence) };
}

function inputDetails(input) {
  demand(object(input) && identifier(input.projectId), "Expected a project ID.");
  demand(input.goal == null || typeof input.goal === "string", "Invalid project goal.");
  demand(Array.isArray(input.items) && Array.isArray(input.phaseEvents), "Expected arrays of items and phase events.");
  const items = distinct(input.items.map((item) => {
    demand(object(item) && identifier(item.id) && text(item.kind) && text(item.status) &&
      (item.active === undefined || typeof item.active === "boolean"), "Invalid source item.");
    // Native adapters provide their established lifecycle semantics without
    // rewriting the original status or equating technical completion with acceptance.
    const status = item.status.toLowerCase().trim();
    const active = item.active ?? !INACTIVE.has(status);
    return { id: item.id, status, active, closed: !active && CLOSED.has(status) };
  }), "item");
  return {
    goal: text(input.goal) ? normalized(input.goal) : null,
    structure: structureOf(input),
    items,
    phase: distinct(input.phaseEvents.map(phaseOf), "phase event"),
  };
}

function basisOf(projectId, details) {
  const basis = {
    version: 1,
    projectId,
    goalDigest: sha(details.goal),
    structureDigest: sha(details.structure),
    phaseDigest: sha(details.phase),
    itemIds: details.items.map(({ id }) => id),
    activeItemIds: details.items.filter(({ active }) => active).map(({ id }) => id),
    phaseEventIds: details.phase.map(({ id }) => id),
  };
  return { ...basis, fingerprint: sha(basis) };
}

export function createBackboneBasis(input) {
  return basisOf(input.projectId, inputDetails(input));
}

function validBasis(basis, projectId) {
  if (!object(basis) || basis.version !== 1 || basis.projectId !== projectId) return false;
  const { version, goalDigest, structureDigest, phaseDigest, itemIds, activeItemIds, phaseEventIds, fingerprint } = basis;
  if (![goalDigest, structureDigest, phaseDigest, fingerprint].every((value) => typeof value === "string" && HEX.test(value))) return false;
  if (![itemIds, activeItemIds, phaseEventIds].every((ids) =>
    strings(ids) && ids.every((id, i) => i === 0 || ids[i - 1] < id))) return false;
  return activeItemIds.every((id) => itemIds.includes(id)) &&
    fingerprint === sha({ version, projectId, goalDigest, structureDigest, phaseDigest, itemIds, activeItemIds, phaseEventIds });
}

function validateRecord(record, projectId) {
  demand(object(record) && record.schema === "team-backbone-review/v1" && record.projectId === projectId,
    "Invalid review record or project mismatch.");
  demand(validBasis(record.basis, projectId) && RESOLUTIONS.has(record.resolution) &&
    reviewText(record.reason) && strings(record.evidence, text) && record.evidence.length > 0 &&
    reviewText(record.recordedBy) && (reviewText(record.responsibleHuman) || record.responsibleHuman === null) &&
    isoTime(record.recordedAt), "Review record has invalid baseline or incomplete provenance.");
  if (record.previousStructureDigest !== undefined) {
    demand(typeof record.previousStructureDigest === "string" && HEX.test(record.previousStructureDigest),
      "Invalid previous structure digest.");
  }
  if (record.resolution === "updated") {
    demand(record.previousStructureDigest && record.previousStructureDigest !== record.basis.structureDigest,
      "Updated resolution requires a different original structure.");
  }
  if (record.resolution === "deferred") {
    demand(reviewText(record.followUp), "Deferred resolution requires a follow-up condition of at most 4000 characters.");
  }
  if (record.revisitAfter !== undefined) demand(record.resolution === "deferred" && isoTime(record.revisitAfter),
    "Invalid deferred revisit time.");
  if (record.priorRequests !== undefined) {
    demand(Array.isArray(record.priorRequests), "Invalid prior review requests.");
    distinct(record.priorRequests.map(phaseOf), "prior review request");
  }
  if (record.request !== undefined) phaseOf(record.request);
  if (record.reviewedAdvisoryIds !== undefined) {
    demand(strings(record.reviewedAdvisoryIds) && record.reviewedAdvisoryIds.length <= 201,
      "Invalid reviewed advisory IDs.");
    demand(record.resolution !== "baseline" || record.reviewedAdvisoryIds.length === 0,
      "An adoption baseline cannot acknowledge a review advisory.");
  }
}

function finding(code, message, itemIds = [], cause = "") {
  return { id: `${code}-${sha([itemIds, cause]).slice(0, 20)}`, code, message, itemIds };
}

function reachable(roots, edges) {
  const seen = new Set();
  const queue = [...roots];
  while (queue.length) {
    const id = queue.pop();
    if (seen.has(id)) continue;
    seen.add(id);
    for (const child of edges.get(id) ?? []) queue.push(child);
  }
  return seen;
}

function graphFindings(projectId, structure, itemIds) {
  const available = new Set(itemIds);
  const roots = structure.backbone?.itemIds ?? [];
  const findings = [];
  const edges = new Map(itemIds.map((id) => [id, []]));
  const indegree = new Map(itemIds.map((id) => [id, 0]));
  for (const id of roots) {
    if (!available.has(id)) findings.push(finding("missing_backbone_item", "Backbone item is absent from the registered item scope.", [id]));
  }
  for (const relation of structure.relations) {
    if (relation.status !== "recorded") continue;
    const { from, to } = relation;
    const invalid = [from, to].filter(({ projectId: pid, itemId }) =>
      (relation.kind === "contains" && (pid !== projectId || itemId === null)) ||
      (pid === projectId && itemId !== null && !available.has(itemId)));
    if (invalid.length) {
      const ids = [...new Set(invalid.map(({ itemId }) => itemId).filter(Boolean))].sort();
      findings.push(finding("invalid_relation_endpoint", "A recorded relation has a missing or invalid local endpoint.", ids, relation.id));
      continue;
    }
    if (relation.kind === "contains") {
      edges.get(from.itemId).push(to.itemId);
      indegree.set(to.itemId, indegree.get(to.itemId) + 1);
    }
  }
  const queue = itemIds.filter((id) => indegree.get(id) === 0);
  while (queue.length) {
    for (const child of edges.get(queue.pop())) {
      indegree.set(child, indegree.get(child) - 1);
      if (indegree.get(child) === 0) queue.push(child);
    }
  }
  const affected = itemIds.filter((id) => indegree.get(id) > 0);
  if (affected.length) findings.push(finding("containment_cycle", "Recorded containment forms a cycle affecting these items.", affected));
  return { findings, assigned: reachable(roots.filter((id) => available.has(id)), edges), edges };
}

function reviewAdvisories(projectId, details, graph) {
  const roots = [...(details.structure.backbone?.itemIds ?? [])].sort();
  const advisories = [];
  if (roots.length > 5)
    advisories.push(finding("backbone_granularity",
      "More than five recorded backbone paths may need a granularity review; keep or adjust them with a reason.", roots));
  const items = new Map(details.items.map((item) => [item.id, item]));
  for (const id of roots) {
    const root = items.get(id);
    const descendants = [...reachable(graph.edges.get(id) ?? [], graph.edges)].sort();
    if (!root || !descendants.length) continue;
    let code;
    let message;
    let affected;
    if (root.closed) {
      const active = descendants.filter((child) => items.get(child)?.active);
      if (!active.length) continue;
      code = "closed_backbone_active_descendants";
      message = "A backbone records a closed stage while recorded descendants remain active; review the relationship and current stages without changing them automatically.";
      affected = [id, ...active];
    } else if (root.active && descendants.every((child) => items.get(child)?.closed)) {
      code = "backbone_descendants_closed";
      message = "All recorded descendants have closed stages while their backbone remains active; review remaining acceptance or coordination. This does not establish backbone completion.";
      affected = [id, ...descendants];
    } else continue;
    // Only the rule's actual evidence determines its identity, not a source commit
    // or unrelated work. Native done-awaiting-verification remains active.
    affected.sort();
    const stages = affected.map((itemId) => {
      const item = items.get(itemId);
      return [itemId, item.status, item.active];
    });
    advisories.push(finding(code, message, affected, [projectId, id, stages]));
  }
  return advisories;
}

export function evaluateBackboneReview(input, record, options = {}) {
  const projectId = typeof input?.projectId === "string" ? input.projectId : "";
  const coverage = {
    source: options.configured === false ? "unconfigured" : "registered",
    items: "registered_scope",
    phase: options.phaseCoverage === "known" ? "known" : "unknown",
    goal: text(input?.goal) ? "recorded" : "unknown",
  };
  const result = { schema: "team-backbone-review-result/v1", projectId, state: "unconfigured",
    fingerprint: null, basis: null, findings: [], coverage };
  if (options.configured === false) return result;

  try {
    const details = inputDetails(input);
    if (record != null) validateRecord(record, projectId);
    const requests = [...(record?.priorRequests ?? []), ...(record?.request ? [record.request] : [])];
    details.phase = distinct([...details.phase, ...requests.map(phaseOf)], "phase event");
    const basis = basisOf(projectId, details);
    result.basis = basis;
    // The semantic basis drives findings; this token also protects the disposition
    // another collaborator may have recorded since the caller inspected it.
    result.fingerprint = record == null ? basis.fingerprint : sha([basis.fingerprint, stable(record)]);
    const graph = graphFindings(projectId, details.structure, basis.itemIds);
    if (record) result.resolution = record.resolution;
    if (graph.findings.length) return { ...result, state: "invalid", findings: graph.findings };
    const advisories = reviewAdvisories(projectId, details, graph);
    // Stage evidence can change without changing the older active-item basis.
    // Bind it to the write token so a stale disposition cannot acknowledge it.
    if (advisories.length)
      result.fingerprint = sha([result.fingerprint, advisories.map(({ id }) => id)]);
    if (!record) return { ...result, state: "needs_review",
      findings: [finding("baseline_required", "Establish the first explicit adoption baseline.")] };

    const previous = record.basis;
    if (previous.goalDigest !== basis.goalDigest)
      result.findings.push(finding("goal_changed", "The recorded project goal or focus changed.", [], basis.goalDigest));
    if (previous.structureDigest !== basis.structureDigest)
      result.findings.push(finding("structure_changed", "The recorded backbone or original relations changed.", [], basis.structureDigest));
    if (previous.phaseDigest !== basis.phaseDigest) {
      const previousEvents = new Set(previous.phaseEventIds);
      const added = basis.phaseEventIds.filter((id) => !previousEvents.has(id));
      result.findings.push(finding("phase_changed", "A registered stage or explicit review request changed.", [], [basis.phaseDigest, added]));
    }
    const previousItems = new Set(previous.activeItemIds);
    const unassigned = basis.activeItemIds.filter((id) => !previousItems.has(id) && !graph.assigned.has(id));
    if (unassigned.length)
      result.findings.push(finding("unassigned_active_items", "New or reactivated items lack a recorded backbone path.", unassigned));
    const reviewed = new Set(record.reviewedAdvisoryIds ?? []);
    result.findings.push(...advisories.filter(({ id }) => !reviewed.has(id)));
    if (record.resolution === "deferred") {
      const now = options.now ?? new Date().toISOString();
      demand(isoTime(now), "Invalid evaluation time.");
      const due = record.revisitAfter !== undefined && Date.parse(now) >= Date.parse(record.revisitAfter);
      if (due) result.findings.push(finding("deferred_due", "The recorded deferment has reached its revisit time.", [], record.revisitAfter));
      if (result.findings.length === 0) return { ...result, state: "deferred" };
    }
    return { ...result, state: result.findings.length ? "needs_review" : "current" };
  } catch (error) {
    if (!(error instanceof TypeError)) throw error;
    return { ...result, state: "invalid", findings: [finding("invalid_input_or_record", error.message)] };
  }
}

export function teamWorkBackboneInput(work, structure, options = {}) {
  demand(object(work) && work.schema === "team-work/v1" && identifier(work.project_id) &&
    object(work.works) && object(work.operations), "Expected the registered team-work/v1 source.");
  const items = Object.entries(work.works).map(([id, value]) => {
    demand(object(value) && value.id === id, "Work item key differs from its ID.");
    return { id, kind: "task", status: value.status };
  });
  const workPath = options.workPath ?? "ai-workplace/work.json";
  demand(text(workPath), "The work source path is required.");
  const phaseEvents = [];
  for (const [id, value] of Object.entries(work.operations)) {
    const request = value?.request;
    demand(object(request) && request.operation_id === id && text(request.action), "Invalid source operation.");
    const stages = {
      change: "change",
      accept: "acceptance",
      handoff: "handoff",
      accept_handoff: "handoff",
      return_handoff: "handoff",
      pause: "stage",
      confirm_stopped: "stage",
    };
    const kind = request.action === "check" && request.payload?.outcome === "failed"
      ? "blocked" : Object.hasOwn(stages, request.action) ? stages[request.action] : null;
    if (kind) phaseEvents.push({ id, kind, evidence: `${workPath}#/operations/${id.replace(/~/g, "~0").replace(/\//g, "~1")}` });
  }
  const input = {
    projectId: work.project_id, goal: options.goal ?? structure?.currentFocus ?? null,
    structure, items, phaseEvents,
  };
  inputDetails(input);
  return input;
}


function commandNeed(condition, code, message) {
  if (!condition) throw Object.assign(new Error(message), { code });
}

export function applyBackboneReviewCommand(input, record, command, options = {}) {
  const now = options.now ?? new Date().toISOString();
  const result = evaluateBackboneReview(input, record, { ...options, now });
  commandNeed(result.state !== "invalid" && result.state !== "unconfigured", "backbone_invalid",
    "Fix the invalid or unconfigured source before writing the review record.");

  let candidate;
  if (command.kind === "request") {
    commandNeed(record, "backbone_baseline_required", "Establish an adoption baseline before requesting review.");
    const request = phaseOf(command.request);
    const previous = [...(record.priorRequests ?? []), record.request].find((event) => event?.id === request.id);
    if (previous) {
      commandNeed(sha(phaseOf(previous)) === sha(request), "backbone_request_conflict",
        "Review request ID already records different content.");
      return { record, result, changed: false };
    }
    commandNeed(command.expected === result.fingerprint, "backbone_stale",
      "Review input changed; inspect the current fingerprint before requesting review.");
    commandNeed(!record.request || record.basis.phaseEventIds.includes(record.request.id),
      "backbone_request_pending", "Keep the outstanding request until it receives a disposition.");
    candidate = { ...record, request };
    if (record.request) candidate.priorRequests = [...(record.priorRequests ?? []), record.request];
  } else {
    const adopting = command.kind === "baseline";
    commandNeed(command.expected === result.fingerprint, "backbone_stale",
      "Review input changed; inspect the current fingerprint before recording.");
    commandNeed(adopting || command.kind === "record", "backbone_command", "Unknown review command.");
    commandNeed((record == null) === adopting, "backbone_baseline",
      "Baseline is first adoption only; use record to resolve a later review.");
    commandNeed(adopting || ["needs_review", "deferred"].includes(result.state), "backbone_no_pending_review",
      "No unresolved backbone review to record.");
    const resolution = adopting ? "baseline" : command.resolution;
    commandNeed(adopting || ["unchanged", "updated", "deferred"].includes(resolution),
      "backbone_resolution", "Expected a supported review disposition.");
    const { reason, evidence, recordedBy, responsibleHuman } = command;
    candidate = { schema: "team-backbone-review/v1", projectId: input.projectId,
      basis: result.basis, resolution, reason, evidence, recordedBy, responsibleHuman, recordedAt: now };
    if (!adopting) {
      const details = inputDetails(input);
      const graph = graphFindings(input.projectId, details.structure, result.basis.itemIds);
      candidate.reviewedAdvisoryIds = reviewAdvisories(input.projectId, details, graph).map(({ id }) => id);
    }
    if (record?.request) candidate.request = record.request;
    if (record?.priorRequests) candidate.priorRequests = record.priorRequests;
    const previous = record?.resolution === "deferred"
      ? record.previousStructureDigest ?? record.basis.structureDigest : record?.basis.structureDigest;
    const structureChanged = previous !== result.basis.structureDigest;
    if (resolution === "updated") {
      commandNeed(structureChanged, "backbone_update_missing", "Updated requires a changed original backbone or relationships.");
      candidate.previousStructureDigest = previous;
    }
    if (resolution === "deferred") {
      candidate.followUp = command.followUp;
      if (command.revisitAfter !== undefined) candidate.revisitAfter = command.revisitAfter;
      if (structureChanged) candidate.previousStructureDigest = previous;
    } else {
      commandNeed(command.followUp === undefined && command.revisitAfter === undefined,
        "backbone_defer_fields", "Follow-up fields require a deferred resolution.");
    }
  }

  const verified = evaluateBackboneReview(input, candidate, { ...options, now });
  commandNeed(verified.state !== "invalid", "backbone_record",
    verified.findings[0]?.message ?? "Proposed review record is invalid.");
  return { record: candidate, result: verified, changed: true };
}
