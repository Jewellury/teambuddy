// SPDX-License-Identifier: AGPL-3.0-or-later
export type BackbonePhase = "goal" | "change" | "acceptance" | "blocked" | "handoff" | "stage";
export interface PhaseEvent { id: string; kind: BackbonePhase; evidence: string }
export interface BackboneEndpoint { projectId: string; itemId?: string }
export interface BackboneRelation {
  id: string;
  kind: "contains" | "contributes_to" | "depends_on" | "needs_decision";
  status: "recorded" | "proposed";
  from: BackboneEndpoint;
  to: BackboneEndpoint;
  statement?: string;
  claim?: "need" | "commitment";
}
export interface BackboneInput {
  projectId: string;
  goal?: string | null;
  structure: {
    schema?: "thoth-collaboration-structure/v1";
    projectId?: string;
    backbone?: { mode: "exploring" | "defined"; itemIds: readonly string[] };
    itemRequirements?: readonly { itemId: string; requirementsRef: { projectId: string; commit: string; path: string } }[];
    relations: readonly BackboneRelation[];
  };
  items: readonly { id: string; kind: string; status: string; active?: boolean }[];
  phaseEvents: readonly PhaseEvent[];
}
export interface BackboneBasis {
  version: 1;
  projectId: string;
  goalDigest: string;
  structureDigest: string;
  phaseDigest: string;
  itemIds: string[];
  activeItemIds: string[];
  phaseEventIds: string[];
  fingerprint: string;
}
export type BackboneResolution = "baseline" | "unchanged" | "updated" | "deferred";
export interface BackboneReviewRecord {
  schema: "team-backbone-review/v1";
  projectId: string;
  basis: BackboneBasis;
  resolution: BackboneResolution;
  reason: string;
  evidence: string[];
  recordedBy: string;
  responsibleHuman: string | null;
  recordedAt: string;
  previousStructureDigest?: string;
  followUp?: string;
  revisitAfter?: string;
  request?: PhaseEvent;
  priorRequests?: PhaseEvent[];
  /** Optional disposition of these exact semantic advisories; old records acknowledge none. */
  reviewedAdvisoryIds?: string[];
}
export interface BackboneReviewOptions {
  configured?: boolean;
  phaseCoverage?: "known" | "unknown";
  now?: string;
}
export interface BackboneFinding { id: string; code: string; message: string; itemIds: string[] }
export interface BackboneReviewResult {
  schema: "team-backbone-review-result/v1";
  projectId: string;
  state: "unconfigured" | "current" | "needs_review" | "deferred" | "invalid";
  /** CAS token binds both current source semantics and the current disposition. */
  fingerprint: string | null;
  basis: BackboneBasis | null;
  findings: BackboneFinding[];
  resolution?: BackboneResolution;
  coverage: {
    source: "unconfigured" | "registered";
    items: "registered_scope";
    phase: "known" | "unknown";
    goal: "recorded" | "unknown";
  };
}
export function createBackboneBasis(input: BackboneInput): BackboneBasis;
export function evaluateBackboneReview(input: BackboneInput, record?: BackboneReviewRecord | null, options?: BackboneReviewOptions): BackboneReviewResult;

export function teamWorkBackboneInput(work: unknown, structure: BackboneInput["structure"] & { currentFocus?: string }, options?: { workPath?: string; goal?: string | null }): BackboneInput;

interface ReviewProvenance { reason: string; evidence: string[]; recordedBy: string; responsibleHuman: string | null }
export type BackboneReviewCommand = { expected: string } & (
  { kind: "request"; request: PhaseEvent } |
  ({ kind: "baseline" } & ReviewProvenance) |
  ({ kind: "record"; resolution: Exclude<BackboneResolution, "baseline">; followUp?: string; revisitAfter?: string } & ReviewProvenance)
);
export function applyBackboneReviewCommand(
  input: BackboneInput, record: BackboneReviewRecord | null, command: BackboneReviewCommand, options?: BackboneReviewOptions,
): { record: BackboneReviewRecord; result: BackboneReviewResult; changed: boolean };
