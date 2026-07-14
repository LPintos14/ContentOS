# Architecture Decision Records (ADR)

**Purpose:** the permanent, append-only log of **technical and architectural** decisions.

An ADR captures a decision, the context that forced it, the options weighed, and the
consequences accepted — so that future contributors understand *why*, not just *what*.

## Conventions

- One file per decision: `NNNN-<slug>.md`, using the [ADR template](../../templates/adr-template.md).
- Numbers are sequential, zero-padded to 4 digits, and **never reused**.
- Records are **append-only**: to change a decision, write a new ADR whose `Supersedes`
  field points back, and set the old one's status to `Superseded by ADR-NNNN`.
- ADRs are for **technical** choices. Business choices are [CDRs](../cdr/).

## When to write one

Write an ADR for any decision that is costly to reverse or shapes the system: a new
top-level directory, a framework or datastore choice, a public contract, a
cross-cutting pattern, a significant dependency.

## Index

| ADR | Title | Status | Date |
|-----|-------|--------|------|
| [0001](0001-documentation-first-foundation.md) | Documentation-first enterprise foundation | Accepted | 2026-07-11 |
| [0002](0002-governing-prompts-and-self-review-gate.md) | Governing prompts as first-class artifacts and the Self-Review gate | Accepted | 2026-07-11 |
| [0003](0003-github-as-consolidated-platform.md) | GitHub as the consolidated platform | Accepted | 2026-07-11 |
| [0004](0004-event-log-storage-and-interface.md) | Event log storage and the event-store interface | Accepted | 2026-07-11 |
| [0005](0005-instance-pinning-by-declared-version.md) | Instance pinning by declared version | Accepted | 2026-07-13 |
| [0006](0006-heartbeat-by-event-recency.md) | Heartbeat by event recency, detection on read | Accepted | 2026-07-13 |
| [0007](0007-cli-as-approval-surface.md) | The CLI as the approval surface | Accepted | 2026-07-13 |
| [0008](0008-two-tier-eval-harness.md) | Two-tier eval harness, runner-agnostic cases | Accepted | 2026-07-14 |
| [0009](0009-agent-identity-and-own-work.md) | Agent identity and the "own work" definition | Accepted | 2026-07-14 |
| [0010](0010-context-budget-in-items-and-bytes.md) | Context budgets in items and bytes | Accepted | 2026-07-14 |
| [0011](0011-learnings-one-file-per-entry.md) | Learnings register — one file per entry | Accepted | 2026-07-14 |
| [0012](0012-distribution-installer-and-claude-skill.md) | Distribution — installer script + Claude Code skill | Accepted | 2026-07-14 |
