# Company Decision Records (CDR)

**Purpose:** the permanent, append-only log of **business, strategic, product,
organizational, legal, and financial** decisions — the choices a *company* makes.

CDRs are the twin of [ADRs](../adr/). Where an ADR records *how we build*, a CDR records
*what the business chooses to do and why*. Many CDRs are fed by the negative phases of the
methodology, especially the
[Strategic Discovery Report](../../../phases/phase-minus1-strategic-discovery/).

## Conventions

- One file per decision: `NNNN-<slug>.md`, using the [CDR template](../../templates/cdr-template.md).
- Numbers are sequential, zero-padded to 4 digits, and **never reused** (independent from
  the ADR sequence).
- **Append-only**: supersede with a new CDR; never rewrite a decided one.
- Each CDR names an accountable **decision-maker** and a **review date** for its success
  measures.

## When to write one

Write a CDR for pricing, target-market choices, go-to-market, hiring plans, legal posture,
major partnerships, committing to `1.0.0`, or any choice that spends money, creates an
obligation, or forecloses options.

## Index

| CDR | Title | Status | Date |
|-----|-------|--------|------|
| [0001](0001-public-source-available-posture.md) | Public repository with a source-available, all-rights-reserved license | Accepted | 2026-07-14 |
| [0002](0002-management-agent-specs-on-demand.md) | Management-layer agent specs — on staffing demand, by the worker pattern | Accepted | 2026-07-14 |
| [0003](0003-quality-manager-audits-the-curator.md) | The Quality Manager audits the Curator | Accepted | 2026-07-14 |
