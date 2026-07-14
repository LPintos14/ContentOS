# ADR-0009: Agent identity and the "own work" definition

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-14 |
| **Deciders** | CTO; Stakeholder (via approved roadmap M5 + REV-11c) |
| **Owner** | CTO |
| **Supersedes** | — |
| **Related** | [SPEC-0005](../../../specs/SPEC-0005-worker-prompts-evals.md), OQ-4, OQ-10, ER-04/REV-11c, [Worker System Design](../../../artifacts/worker-system-design-2026-07-11.md) (Reviewer spec) |

## Context

Reviewer independence (OQ-4) requires a technical definition of "own work" for agents
(OQ-10); the enterprise review (ER-04) widened this to a general identity model for
thousands of agents. The event log already records an `actor` string; what must it mean?

## Decision

1. **Identity format:** `org/project/role/instance` — e.g.
   `liliana/contentos/engineer/e1`. Shorter forms are accepted (plain OS user for
   humans at solo scale) but agents SHOULD use the full form; every engagement's events
   additionally record the **prompt version** in play (the brief names it), so "who"
   always includes "running what".
2. **"Own work" =** the producing engagement's `(role, instance)` pair. A Reviewer must
   **refuse** any engagement whose deliverable was produced by an actor with its same
   `(role, instance)` — and, until instances are plural, the practical rule is simpler:
   *the Reviewer never reviews a deliverable whose producing events carry its own actor
   string*. The producer's actor is part of the review brief (inputs), so the check
   needs no external lookup.
3. **Enforcement layers:** the Reviewer prompt carries the refusal as a guardrail
   (structurally eval-checked, Tier 1); the review brief must name the producer
   (execution contract); engine-level enforcement (task engine refusing the assignment
   mechanically) is a named follow-up for when review assignments become engine-driven.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **A. Namespaced actor + (role, instance) rule (chosen)** | Rides the existing event field (ER-04's seam); human-readable; org/project segments pre-provision multi-tenancy (ER-02) | Advisory until engine-enforced — accepted, with the follow-up named |
| B. Model-based identity ("a different model = independent") | Simple | Wrong axis: the same prompt+context on another model is not independent judgment; models change under vendors' feet |
| C. Session-based identity | Trivially available | Two sessions of the same agent are the same reviewer in every way that matters |

## Consequences

- **Positive:** identity is queryable from the log today; the refusal rule is testable
  (M5's AC-3); multi-org namespacing exists before multi-org does.
- **Trade-offs:** honest limitation — at solo scale with one model vendor, reviewer
  independence is *procedural* (different role prompt, different context, producer named)
  rather than *substrate* independence. Recorded here so nobody mistakes it for more.
- **Follow-ups:** engine-enforced assignment checks; per-instance counters when worker
  instances multiply; revisit substrate independence at the second model vendor.

## Compliance

Tier-1 evals require the refusal guardrail in the Reviewer prompt; the identity format
is documented in the CLI (`CONTENTOS_ACTOR`); OQ-4 and OQ-10 are closed.
