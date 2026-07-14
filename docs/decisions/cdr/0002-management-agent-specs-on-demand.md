# CDR-0002: Management-layer agent specs — on staffing demand, by the worker pattern

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-14 |
| **Decision-maker** | Stakeholder (via M8 approval) |
| **Consulted** | CTO (proposal per OQ-9's charter) |
| **Category** | People / Ops |
| **Related** | OQ-9 (SR4-2), [Worker System Design](../../../artifacts/worker-system-design-2026-07-11.md), [SPEC-0005](../../../specs/SPEC-0005-worker-prompts-evals.md), [SPEC-0008](../../../specs/SPEC-0008-governance-closeout.md) |

## Context

Phase 4's self-review flagged (SR4-2 → OQ-9) that managers and executives are AI roles
with no agent-grade specs (memory, tools, retries, evals) — a governance gap above the
worker layer. The charter: CTO proposal to the CEO before the Implement rung ends.

## Decision

**Management/executive agent specs are written on staffing demand, using the
established worker pattern** — the 12-attribute spec (Phase 4 form) + eval-gated prompt
spec (SPEC-0005 form) + Worker-Contract semantics extended with the seat's decision
rights. The **trigger:** the first time an agent (not the operator+stakeholder pair)
actually holds a management seat's duties — in practice, when a second concurrent
project or the first post-discovery production workload makes human-in-the-loop
management the bottleneck.

## Options considered

| Option | Upside | Downside | Cost/Risk |
|--------|--------|----------|-----------|
| **A. On-demand by the proven pattern (chosen)** | Zero speculative inventory (the REV-6 principle); the pattern is now proven end-to-end (M5) | The gap persists until triggered — acceptable: today those duties are demonstrably held by the operator under the stakeholder's gates | Trigger missed → caught by the roadmap's standing quarterly review |
| B. Write all six specs now | Complete on paper | Unstaffable specs age unused, drift from reality, and cost review cycles now | Inventory rot |

## Consequences

- **Commitments:** the trigger is recorded in the operating tasks (a parked governance
  task reviews it with OQ-2's SLA review); specs follow the worker pattern when written.
- **Forecloses:** nothing.

## Success measures

When triggered: seat spec + prompt + evals land within one milestone-sized PR, using
only existing machinery. OQ-9 is closed as *decided* (deferral with owner, trigger, and
pattern — not silence).

## Reversibility

Two-way: the CEO may order specs earlier at any time.
