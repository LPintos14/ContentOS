# Knowledge Operations Guide

> The Curator's duties made concrete (SPEC-0006 / M6): write paths, cadences, pruning,
> and query routing — mechanizing the approved
> [Knowledge System Design](../../artifacts/knowledge-system-design-2026-07-11.md) §§5–13.

## Write paths (who writes what, where)

| Writer | Writes | Mediation |
|--------|--------|-----------|
| Workers (end of engagement) | Artifact + engagement log | Automatic (Operational/Episodic tiers) |
| Workers (shared knowledge) | **Proposal** for a learning | Curator places: accept into the register, merge with an existing entry, or decline with reason |
| Curator | Register entries, index rows, pruning status flips | Through review like any change |
| The engine | Events | Append-only, never mediated |

Reads are open to every role; only shared writes are mediated. Placing a learning =
one file + one index row **in the same change** (CI enforces both — ADR-0011).

## Cadences

| Duty | Cadence | Mechanics |
|------|---------|-----------|
| Distillation (episodes → learnings) | Weekly | Review the week's escalations, rework loops, review findings; propose entries |
| Index freshness | Continuous | `check_index` in CI — mechanical, not memory |
| Linkage audit | Quarterly (sampled) + every CI run (structural) | `audit_links` + a manual sample of decision↔artifact↔event chains |
| Archive authorization | Quarterly | Per the long-term-memory design; nothing archives with unpaid distillation debt |
| Pruning | On staleness | Flip Status to Pruned + index update; the file stays — even forgetting is on the record |

## Query routing (concrete)

| Question | Route |
|----------|-------|
| "Has X been tried / what happened?" | `artifacts/learnings/README.md` index by tag/title → entry → its cited sources |
| "What did we decide about X, and why?" | `docs/decisions/adr/README.md` (or cdr) → decision → its Related links |
| "What is current of record for X?" | `artifacts/README.md` index (Status + Superseded-by columns) |
| "What governs X?" | `docs/README.md` handbook index → the one foundation doc |
| "Who did what, when?" | The event streams (`logs/events/`) via `task show` / replay |

## The health check

A register nobody reads is a graveyard: the M7 digest reports register reads/writes and
entry counts; the semantic-search trigger (> 200 entries or > 10% routing misses) and
the Quality Manager's audit of the Curator (OQ-16, M8) complete the loop.
