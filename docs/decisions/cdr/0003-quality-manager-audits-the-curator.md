# CDR-0003: The Quality Manager audits the Curator

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-14 |
| **Decision-maker** | Stakeholder (via M8 approval) |
| **Consulted** | CTO (proposal per OQ-16's charter) |
| **Category** | Ops |
| **Related** | OQ-16 (SR6-1), [Knowledge System Design](../../../artifacts/knowledge-system-design-2026-07-11.md) §15, [Knowledge Operations](../../../docs/guides/knowledge-operations.md), [SPEC-0008](../../../specs/SPEC-0008-governance-closeout.md) |

## Context

The Curator audits the knowledge system (index freshness, linkage, distillation), but
nothing audited the Curator — a self-audit gap the Phase 6 self-review flagged (SR6-1 →
OQ-16).

## Decision

**The Quality Manager audits the Curator, annually**, sampling: (a) learnings against
their cited sources (does the evidence support the learning?), (b) declined proposals
(was anything wrongly rejected?), (c) index/linkage audit results, and (d) pruning
events (was anything forgotten improperly?). Findings land as learnings or standards
proposals like any other quality output. Continuously, the mechanical layer already
watches: `check_index`/`audit_links` in CI and the digest's register-activity line.

## Options considered

| Option | Upside | Downside | Cost/Risk |
|--------|--------|----------|-----------|
| **A. QM annual audit + mechanical continuous (chosen)** | Uses the existing quality authority (its decision right *is* the bar); cheap; independence preserved (QM ≠ Curator by role) | Annual cadence is coarse — mitigated by the continuous mechanical layer | Low |
| B. CTO audits | Deep context | CTO owns the taxonomy format — auditing its own design choices | Self-audit again |
| C. External audit | Maximal independence | Cost without a workload demanding it | Premature |

## Consequences

- **Commitments:** first audit due one year from the register's opening (2027-07);
  registered alongside the operating reviews.
- **Forecloses:** nothing.

## Success measures

Audit findings actionable (or a justified clean pass); zero append-only violations
found outside the audit (the audit finds them first, or there are none).

## Reversibility

Two-way: cadence and auditor can change by a future CDR.
