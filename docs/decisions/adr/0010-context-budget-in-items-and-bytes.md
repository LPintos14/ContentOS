# ADR-0010: Context budgets in items and bytes

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-14 |
| **Deciders** | CTO; Stakeholder (via approved roadmap M5) |
| **Owner** | CTO |
| **Supersedes** | — |
| **Related** | [SPEC-0005](../../../specs/SPEC-0005-worker-prompts-evals.md), OQ-15, [Knowledge System Design](../../../artifacts/knowledge-system-design-2026-07-11.md) §10 |

## Context

The knowledge design's context management (§10) requires a *hard budget* per engagement
brief, but tokens — the natural unit — are model-dependent: the same brief costs
different tokens on different models, so a token ceiling isn't portable (OQ-15).

## Decision

**Budgets are declared in `max_sources` (count of loaded items) and `max_bytes` (total
size of loaded sources).** Both are model-agnostic, measurable before any model call,
and enforceable at brief-assembly time. Brief fields: `max_sources` (default 12) and
`max_bytes` (default 262144 — 256 KiB). Exceeding the budget forces prioritization by
tier order (canonical survives first, per the knowledge design); a brief that cannot fit
its own required context remains a structural escalation.

Bytes are a *proxy* for tokens (roughly 3–4 bytes/token in English prose) — imprecise by
design and honest about it: the ceiling exists to force selection, not to meter cost.
Cost metering stays with the CFO's per-vendor reporting.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **A. Items + bytes (chosen)** | Portable, pre-computable, zero-dep enforceable | Imprecise vs. real token limits — acceptable for a selection-forcing ceiling |
| B. Tokens via a bundled tokenizer | Precise per model | A dependency + a per-model table to maintain; breaks on every new model |
| C. No hard budget (guidance only) | No machinery | "Load everything just in case" wins by default — the anti-pattern §10 exists to kill |

## Consequences

- **Positive:** briefs declare budgets today; the assembly order + freshness rules get
  their enforcement hook; works identically across vendors.
- **Trade-offs:** a budget-compliant brief can still exceed a small model's window —
  the runner reports it and the brief re-prioritizes; acceptable at current scale.
- **Follow-ups:** revisit precise metering if/when a cost trigger fires (CFO pack,
  Infrastructure §17 CI-cost row analog for model spend).

## Compliance

Brief schema documents both fields; the worker prompts instruct selection by tier order
within budget; OQ-15 is closed.
