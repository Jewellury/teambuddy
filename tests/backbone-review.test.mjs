import assert from "node:assert/strict";
import test from "node:test";
import {
  applyBackboneReviewCommand, createBackboneBasis, evaluateBackboneReview, teamWorkBackboneInput,
} from "../tools/backbone-review/review.mjs";

const time = { now: "2025-05-01T12:00:00Z", phaseCoverage: "known" };
const provenance = { reason: "Observed the original project records.", evidence: ["work.json#/works"], recordedBy: "alice/ai", responsibleHuman: "alice" };
const work = (id, status = "ready") => ({ id, kind: "task", status });
const event = (id, kind = "stage") => ({ id, kind, evidence: `work.json#/operations/${id}` });
const relation = (id, from, to, status = "recorded") => ({ id, status, kind: "contains",
  from: { projectId: "example", itemId: from }, to: { projectId: "example", itemId: to }, statement: "Grouping basis" });
const input = (options = {}) => ({ projectId: "example", goal: "Original goal",
  structure: { backbone: { mode: "defined", itemIds: ["A"] }, relations: [relation("a-b", "A", "B")] },
  items: [work("A"), work("B")], phaseEvents: [], ...options });
const codes = (result) => result.findings.map(({ code }) => code);
const check = (facts, record, options = time) => evaluateBackboneReview(facts, record, options);
const command = (facts, record, value) => applyBackboneReviewCommand(facts, record,
  { ...provenance, expected: check(facts, record).fingerprint, ...value }, time);
const baseline = (facts = input()) => command(facts, null, { kind: "baseline" }).record;

test("exploration and explicit baseline preserve unknown goal and distinguish adoption", () => {
  const facts = input({ goal: null, structure: { backbone: { mode: "exploring", itemIds: [] }, relations: [] } });
  assert.equal(check(facts, null, { configured: false }).state, "unconfigured");
  assert.equal(check(facts, null).coverage.goal, "unknown");
  assert.deepEqual(codes(check(facts, null)), ["baseline_required"]);
  const initial = baseline(facts);
  assert.equal(initial.resolution, "baseline");
  assert.equal(check(facts, initial).state, "current");
  const tampered = { ...initial, basis: { ...initial.basis, goalDigest: "0".repeat(64) } };
  assert.equal(check(facts, tampered).state, "invalid");
});

test("semantic ordering and routine progress do not generate new review", () => {
  const original = input();
  const record = baseline(original);
  const normal = input({ items: [work("B", "running"), work("A", "submitted")] });
  assert.equal(createBackboneBasis(normal).fingerprint, record.basis.fingerprint);
  assert.equal(check(normal, record).state, "current");
  const unknown = input({ items: [...normal.items, work("C", "unknown")] });
  assert.equal(check(unknown, record).state, "current");
});

test("changed goals, recorded phases and new active unassigned IDs are stable findings", () => {
  const record = baseline();
  const next = input({ goal: "Changed", items: [work("A"), work("B"), work("C"), work("D", "accepted")],
    phaseEvents: [event("handoff-1", "handoff")] });
  const first = check(next, record);
  assert.equal(first.state, "needs_review");
  assert.deepEqual(codes(first), ["goal_changed", "phase_changed", "unassigned_active_items"]);
  assert.deepEqual(first.findings[2].itemIds, ["C"]);
  assert.deepEqual(check(next, record), first);
  assert.throws(() => command(next, record, { kind: "record", resolution: "unchanged", expected: record.basis.fingerprint }),
    { code: "backbone_stale" });
  assert.throws(() => command(next, record, { kind: "record", resolution: "updated" }), { code: "backbone_update_missing" });
  assert.equal(command(next, record, { kind: "record", resolution: "unchanged" }).result.state, "current");
});

test("recorded local containment detects cycles and absent endpoints even after initial adoption", () => {
  const record = baseline();
  const facts = input({ structure: { ...input().structure,
    relations: [relation("a-b", "A", "B"), relation("b-a", "B", "A"), relation("b-z", "B", "Z")] } });
  const invalid = check(facts, record);
  assert.equal(invalid.state, "invalid");
  assert.deepEqual(codes(invalid), ["invalid_relation_endpoint", "containment_cycle"]);
  assert.throws(() => command(facts, record, { kind: "record", resolution: "deferred", followUp: "Later" }),
    { code: "backbone_invalid" });
  const proposed = input({ structure: { ...input().structure, relations: [relation("a-b", "A", "B"), relation("b-a", "B", "A", "proposed")] } });
  assert.equal(check(proposed, record).state, "needs_review");
  assert.equal(command(proposed, record, { kind: "record", resolution: "updated" }).result.state, "current");
});

test("deferred review remains visible, reopens on new inputs or due time and can later report the real update", () => {
  const original = baseline();
  const changed = input({ structure: { ...input().structure, backbone: { mode: "defined", itemIds: ["B"] } } });
  const deferred = command(changed, original, { kind: "record", resolution: "deferred", followUp: "Discuss with Alice",
    revisitAfter: "2025-05-02T12:00:00Z", responsibleHuman: null });
  assert.equal(deferred.result.state, "deferred");
  assert.equal(deferred.record.responsibleHuman, null);
  assert.equal(check(changed, deferred.record, { ...time, now: deferred.record.revisitAfter }).state, "needs_review");
  assert.deepEqual(codes(check({ ...changed, goal: "New direction" }, deferred.record)), ["goal_changed"]);
  const update = command(changed, deferred.record, { kind: "record", resolution: "updated" }).record;
  assert.equal(update.previousStructureDigest, original.basis.structureDigest);
});

test("request events remain pending until disposition and exact IDs are idempotent across later requests", () => {
  const facts = input();
  const first = { kind: "request", request: event("q-1") };
  const record = command(facts, baseline(), first).record;
  assert.deepEqual(codes(check(facts, record)), ["phase_changed"]);
  assert.throws(() => command(facts, record, { kind: "request", request: event("q-2") }), { code: "backbone_request_pending" });
  const disposition = command(facts, record, { kind: "record", resolution: "unchanged" }).record;
  const second = command(facts, disposition, { kind: "request", request: event("q-2") }).record;
  assert.equal(command(facts, second, { ...first, expected: disposition.basis.fingerprint }).changed, false);
  assert.throws(() => command(facts, second, { kind: "request", request: event("q-1", "change") }),
    { code: "backbone_request_conflict" });
});

test("team-work adapter selects actual stage verbs and stable repository locators", () => {
  const entries = [
    ["start", "start", {}], ["result", "result", {}], ["tested", "check", { outcome: "passed" }],
    ["blocked/1", "check", { outcome: "failed" }], ["delivered", "accept", {}], ["handover", "accept_handoff", {}],
    ["changed", "change", {}],
  ];
  const operations = Object.fromEntries(entries.map(([id, action, payload]) =>
    [id, { request: { action, operation_id: id, payload } }]));
  const facts = teamWorkBackboneInput({ schema: "team-work/v1", project_id: "example", works: { A: work("A"), B: work("B") }, operations },
    { ...input().structure, currentFocus: "Original goal" }, { workPath: "data/work.json" });
  assert.deepEqual(facts.phaseEvents, [
    { id: "blocked/1", kind: "blocked", evidence: "data/work.json#/operations/blocked~11" },
    { id: "delivered", kind: "acceptance", evidence: "data/work.json#/operations/delivered" },
    { id: "handover", kind: "handoff", evidence: "data/work.json#/operations/handover" },
    { id: "changed", kind: "change", evidence: "data/work.json#/operations/changed" },
  ]);
});

test("review provenance and follow-up fit the published field limits", () => {
  const facts = input();
  assert.throws(() => command(facts, null, { kind: "baseline", reason: "x".repeat(4001) }), { code: "backbone_record" });
  const changed = { ...facts, goal: "New" };
  assert.throws(() => command(changed, baseline(facts), {
    kind: "record", resolution: "deferred", followUp: "x".repeat(4001),
  }), { code: "backbone_record" });
});

test("a stale collaborator cannot overwrite a newly recorded deferment", () => {
  const original = baseline();
  const changed = input({ goal: "Changed direction" });
  const stale = check(changed, original);
  const deferred = command(changed, original, {
    kind: "record", resolution: "deferred", followUp: "Wait for the responsible person's decision",
  });
  assert.equal(deferred.result.state, "deferred");
  assert.equal(deferred.result.basis.fingerprint, stale.basis.fingerprint);
  assert.notEqual(deferred.result.fingerprint, stale.fingerprint);
  assert.throws(() => command(changed, deferred.record, {
    kind: "record", resolution: "unchanged", expected: stale.fingerprint,
  }), { code: "backbone_stale" });
  assert.equal(check(changed, deferred.record).state, "deferred");
  const reordered = Object.fromEntries(Object.entries(deferred.record).reverse());
  assert.equal(check(changed, reordered).fingerprint, deferred.result.fingerprint);
});

test("native lifecycle semantics preserve pending verification without reviving history", () => {
  const record = baseline();
  const facts = input({ items: [work("A"), work("B"),
    { ...work("C", "done"), active: true },
    { ...work("D", "verified"), active: false },
    { id: "E", kind: "decision", status: "superseded", active: false },
  ] });
  assert.deepEqual(check(facts, record).findings.find((x) => x.code === "unassigned_active_items").itemIds, ["C"]);
  assert.equal(facts.items[2].status, "done");
  assert.equal(check({ ...facts, items: [{ ...work("A"), active: "yes" }] }, record).state, "invalid");
});

const trunks = (count) => {
  const ids = Array.from({ length: count }, (_, index) => `T${index + 1}`);
  return input({ structure: { backbone: { mode: "defined", itemIds: ids }, relations: [] }, items: ids.map((id) => work(id)) });
};
const advice = (result, code) => result.findings.find((entry) => entry.code === code);

test("five trunks are quiet and six produce an advisory rather than invalid structure", () => {
  const five = trunks(5);
  assert.equal(check(five, baseline(five)).state, "current");
  const six = trunks(6);
  const record = baseline(six);
  const result = check(six, record);
  assert.equal(result.state, "needs_review");
  assert.deepEqual(advice(result, "backbone_granularity").itemIds, six.structure.backbone.itemIds);
  assert.equal(record.resolution, "baseline");
  assert.deepEqual(six.structure.backbone.itemIds, trunks(6).structure.backbone.itemIds);
  const kept = command(six, record, { kind: "record", resolution: "unchanged" });
  assert.equal(kept.result.state, "current");
  assert.deepEqual(kept.record.reviewedAdvisoryIds, [advice(result, "backbone_granularity").id]);
  assert.equal(check(six, kept.record).state, "current");
  assert.ok(advice(check(trunks(7), kept.record), "backbone_granularity"));
});

test("advisories stay stable across unrelated changes and old records acknowledge none", () => {
  const facts = trunks(6);
  const oldRecord = baseline(facts);
  delete oldRecord.reviewedAdvisoryIds;
  const first = advice(check(facts, oldRecord), "backbone_granularity");
  assert.ok(first);
  assert.equal(advice(check(facts, { ...oldRecord, reviewedAdvisoryIds: [] }), "backbone_granularity").id, first.id);
  const reordered = { ...facts, goal: "Another goal", items: [...facts.items].reverse().map((item) => ({ ...item, status: "running" })),
    structure: { ...facts.structure, backbone: { ...facts.structure.backbone, itemIds: [...facts.structure.backbone.itemIds].reverse() } } };
  assert.equal(advice(check(reordered, oldRecord), "backbone_granularity").id, first.id);
  const kept = command(facts, oldRecord, { kind: "record", resolution: "unchanged" }).record;
  assert.equal(advice(check({ ...facts, items: [...facts.items, work("unrelated", "unknown")] }, kept), "backbone_granularity"), undefined);
  assert.equal(check(facts, { ...kept, reviewedAdvisoryIds: [first.id, first.id] }).state, "invalid");
  assert.equal(check(facts, { ...kept, reviewedAdvisoryIds: "all" }).state, "invalid");
});

test("closed descendants prompt review without completing their active backbone", () => {
  const original = input();
  const record = baseline(original);
  const facts = input({ items: [work("A"), { ...work("B", "verified"), active: false }] });
  const before = structuredClone(facts);
  const result = check(facts, record);
  assert.equal(result.state, "needs_review");
  assert.deepEqual(advice(result, "backbone_descendants_closed").itemIds, ["A", "B"]);
  assert.deepEqual(facts, before);
  const kept = command(facts, record, { kind: "record", resolution: "unchanged" }).record;
  assert.equal(check(facts, kept).state, "current");
  // The same affected IDs with a different explicit terminal state need a fresh look.
  const changedStage = input({ items: [work("A"), { ...work("B", "cancelled"), active: false }] });
  const renewed = advice(check(changedStage, kept), "backbone_descendants_closed");
  assert.ok(renewed);
  assert.notEqual(renewed.id, advice(result, "backbone_descendants_closed").id);
});

test("a closed backbone with active descendants is distinct from native done awaiting verification", () => {
  const facts = input({ items: [{ ...work("A", "verified"), active: false }, { ...work("B", "done"), active: true }] });
  const result = check(facts, baseline(facts));
  assert.deepEqual(advice(result, "closed_backbone_active_descendants").itemIds, ["A", "B"]);
  const pending = input({ items: [{ ...work("A", "done"), active: true }, work("B")] });
  assert.equal(check(pending, baseline(pending)).state, "current");
  const unknownChild = input({ items: [work("A"), { ...work("B", "unknown"), active: false }] });
  assert.equal(check(unknownChild, baseline(unknownChild)).state, "current");
  const unknownRoot = input({ items: [{ ...work("A", "unknown"), active: false }, work("B")] });
  assert.equal(check(unknownRoot, baseline(unknownRoot)).state, "current");
});

test("withdrawn native decisions are closed only when the owning adapter marks them inactive", () => {
  const withdrawn = { id: "B", kind: "decision", status: "withdrawn", active: false };
  const facts = input({ items: [work("A"), withdrawn] });
  assert.deepEqual(advice(check(facts, baseline(facts)), "backbone_descendants_closed").itemIds, ["A", "B"]);
  const stillEffective = input({ items: [work("A"), { ...withdrawn, active: true }] });
  assert.equal(check(stillEffective, baseline(stillEffective)).state, "current");
});

test("stage comparisons follow recorded containment transitively and not dependency or contribution edges", () => {
  const facts = input({ items: [work("A"), work("B", "completed"), work("C")],
    structure: { ...input().structure, relations: [relation("a-b", "A", "B"), relation("b-c", "B", "C")] } });
  assert.equal(advice(check(facts, baseline(facts)), "backbone_descendants_closed"), undefined);
  const closed = { ...facts, items: [work("A"), work("B", "completed"), work("C", "accepted")] };
  assert.deepEqual(advice(check(closed, baseline(closed)), "backbone_descendants_closed").itemIds, ["A", "B", "C"]);
  for (const kind of ["depends_on", "contributes_to"]) {
    const separate = input({ items: [work("A"), work("B", "completed")], structure: { ...input().structure,
      relations: [{ ...relation("a-b", "A", "B"), kind }, { ...relation("b-a", "B", "A"), kind }] } });
    assert.equal(check(separate, baseline(separate)).state, "current");
  }
  const proposed = input({ items: [work("A"), work("B", "completed")], structure: { ...input().structure,
    relations: [relation("a-b", "A", "B", "proposed")] } });
  assert.equal(check(proposed, baseline(proposed)).state, "current");
});

test("deferred advisory stays quiet until due and a changed stage invalidates an old disposition token", () => {
  const facts = input({ items: [work("A"), work("B", "completed")] });
  const record = baseline(facts);
  const deferred = command(facts, record, { kind: "record", resolution: "deferred", followUp: "Check remaining acceptance",
    revisitAfter: "2025-05-02T12:00:00Z" });
  assert.equal(deferred.result.state, "deferred");
  assert.equal(check(facts, deferred.record).state, "deferred");
  assert.ok(advice(check(facts, deferred.record, { ...time, now: "2025-05-02T12:00:00Z" }), "deferred_due"));
  const changed = input({ items: [work("A"), work("B", "cancelled")] });
  assert.equal(createBackboneBasis(facts).fingerprint, createBackboneBasis(changed).fingerprint);
  const observed = check(facts, deferred.record);
  assert.notEqual(check(changed, deferred.record).fingerprint, observed.fingerprint);
  assert.throws(() => command(changed, deferred.record, { kind: "record", resolution: "unchanged", expected: observed.fingerprint }),
    { code: "backbone_stale" });
  assert.ok(advice(check(changed, deferred.record), "backbone_descendants_closed"));
});
