# Phase 8 — Roadmap Design Guide

Milestone discipline, estimation rules, and the traceability closeout.

---

## What makes a milestone

A milestone is a **deployment seam**: the smallest set of changes that

1. lands on `main` through the normal gate, alone;
2. leaves the framework working (every prior capability intact);
3. is testable by its own named checks (its acceptance criteria run in CI or by a named
   human step);
4. reverts alone (its rollback procedure does not undo neighbors).

Anti-patterns: thematic milestones ("all documentation"), horizon milestones ("everything
for launch"), and milestone chains so coupled that only the last one is testable.

## The milestone record — required fields

| Field | Discipline |
|-------|-----------|
| **Goal** | One sentence; what exists after that didn't before. |
| **Scope** | The tickets it implements (ARF/REV/OQ IDs + new work), explicitly. |
| **Deliverables** | Artifacts, code units, ADRs/SPECs/CDRs produced. |
| **Acceptance criteria** | Numbered, machine- or named-human-verifiable. |
| **Documentation** | Which docs change in the same PRs. |
| **Rollback** | Concrete procedure; what is safe to lose and what must survive. |
| **Difficulty** | S / M / L / XL, with one line of reasoning. |
| **Dependencies** | Milestone IDs only (DAG). |
| **Risks** | Named risk → mitigation, per risk. |

## Estimation rules

- **Difficulty is relative to the executor** — here, AI workers under human review; a
  well-spec'd mechanical change is S even if large; anything touching state migration or
  identity is M+ regardless of size.
- **Dependencies are technical, not preferential.** "Nicer to do first" is ordering
  input, not a dependency.
- **Order:** topological sort of the DAG; ties broken by (a) risk reduction first,
  (b) unlocking value earliest.
- **Risks:** each milestone names its top risks with a mitigation *inside the plan*
  (a spike, an ADR-first step, a feature flag) — not a hope.

## The traceability closeout

Build the matrix **first**, from the approved artifacts: every open ARF, every REV with
an implementation ticket, every OQ. Then cut milestones to cover the matrix. Items may be:

- **Assigned** — to exactly one milestone;
- **Deferred** — with an owner and a date-or-trigger (e.g. "post-discovery CDR",
  "12 months of clean closes");
- **Done** — already resolved (say where).

An item in no bucket fails the phase gate.

## Parallel tracks

The roadmap may declare tracks that run alongside implementation (e.g. running Phase -1
discovery for a real business) — but a track is not a milestone; it gets its own gate
(its phase's gate), not a milestone record.
