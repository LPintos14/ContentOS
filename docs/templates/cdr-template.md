# CDR-NNNN: <short decision title>

> **Company Decision Record.** For business, strategic, product, organizational, legal, or
> financial decisions — the choices a *company* makes, as opposed to the technical choices
> an [ADR](adr-template.md) records. Copy to `docs/decisions/cdr/NNNN-<slug>.md`.
> Append-only: supersede, never rewrite.

| Field | Value |
|-------|-------|
| **Status** | `Proposed` \| `Accepted` \| `Superseded by CDR-NNNN` \| `Reversed` |
| **Date** | `YYYY-MM-DD` |
| **Decision-maker** | `<accountable person/role>` |
| **Consulted** | `<stakeholders>` |
| **Category** | `Strategy \| Product \| Market \| Finance \| Legal \| People \| Ops` |
| **Related** | `<CDR-NNNN, ADR-NNNN, SPEC-NNNN, discovery report>` |

## Context

The business situation, opportunity, or pressure forcing a choice. Include the relevant
facts and constraints — market, budget, timeline, legal, competitive. Link the
[Strategic Discovery Report](../../phases/phase-minus1-strategic-discovery/) or other
source material.

## Decision

The choice, in one sentence, then the detail. *"We will …"*

## Options considered

| Option | Upside | Downside | Cost/Risk |
|--------|--------|----------|-----------|
| **A. <chosen>** | … | … | … |
| B. <alternative> | … | … | … |

Explain the rationale for the chosen path.

## Consequences

- **Commitments this creates** (money, headcount, obligations).
- **What it forecloses** (options we give up).
- **Risks accepted** and their mitigations (link the risk register / discovery report).

## Success measures

The KPIs or signals that will tell us this decision was right — and the date we will
review it.

## Reversibility

Is this a one-way door or a two-way door? If reversible, how and at what cost.
