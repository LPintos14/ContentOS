# ADR-0002: Governing prompts as first-class artifacts and the Self-Review gate

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-11 |
| **Deciders** | Founding Principal Software Architect |
| **Owner** | Architecture |
| **Supersedes** | — |
| **Related** | [ADR-0001](0001-documentation-first-foundation.md), [prompts/](../../../prompts/), [orchestrator](../../../orchestrator/README.md) |

## Context

ContentOS is AI-native: prompts are not chat messages but production artifacts that govern
how every phase runs. Two cross-cutting prompts emerged that no single phase owns — the
**Master Prompt** (the Chief Software Architect identity that holds across all design and
build phases) and the **Self-Review** (a quality checklist applied after each build phase,
1–8, before advancing). They need a home, versioning, and — critically — enforcement, or
the self-review degrades into a suggestion.

## Decision

We will introduce a top-level `prompts/` directory for **governing prompts** that span
phases, documented per the [prompt template](../../templates/prompt-template.md), and we
will enforce the Self-Review **mechanically in the orchestrator**: the shared checks are
defined once in `pipeline.json` (`self_review.checks`), any phase manifest with
`"self_review": true` inherits them as gate criteria, and `advance` refuses until all nine
are satisfied alongside the phase's own exit criteria.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **A. `prompts/` dir + orchestrator-enforced gate (chosen)** | One source of truth; the review is unskippable; phases opt in declaratively | Slightly more runner logic |
| B. Paste the self-review manually after each phase | Zero tooling | Relies on discipline; silently skippable — the exact failure gates exist to prevent |
| C. Duplicate the checks into every phase manifest | Simple runner | Nine checks copied per phase drift apart; violates one-source-of-truth |

## Consequences

- **Positive:** the self-review is structurally unskippable; prompts get the same review
  and versioning discipline as code; future build phases opt in with one manifest flag.
- **Trade-offs:** discovery-style phases must explicitly declare `"self_review": false`,
  keeping the exemption visible and deliberate.
- **Follow-ups:** phases 1–8, as they are added, set `"self_review": true` in their
  manifests.

## Compliance

The orchestrator's `gate_passes` treats self-review checks as mandatory whenever the phase
opts in — verified by the runner's gate tests. `status` displays the self-review checklist
so its state is always observable.
