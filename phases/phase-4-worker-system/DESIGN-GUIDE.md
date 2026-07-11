# Phase 4 — Worker System Design Guide

The 12 attributes, the common Worker Contract, and the rules that keep workers single-purpose.

---

## The Worker Contract (applies to every worker)

Every worker operates inside the same envelope, so the system stays uniform as workers
multiply:

```
        engagement in                       engagement out
  ┌──────────────────────┐             ┌──────────────────────┐
  │ brief + inputs       │   worker    │ artifact + log       │
  │ (from a Manager)     │ ──────────▶ │ (to gate/consumer)   │
  └──────────────────────┘  stateless  └──────────────────────┘
              ▲                                   │
              │        Knowledge layer            ▼
              └──── reads sources ──── writes learnings (via Curator)
```

- **Engagement-scoped:** a worker exists per engagement — briefed, runs, delivers, ends.
- **Stateless:** nothing persists inside the worker between engagements. What must be
  remembered is written to the Knowledge layer (through the Curator) or the repository.
- **One artifact out:** every engagement produces exactly one primary deliverable plus its log.
- **Idempotent:** re-running an engagement with the same brief and inputs is always safe.

## The 12 attributes — how to write each

1. **Single responsibility** — one sentence, no "and". The splitting test: if two halves
   could be briefed separately, they are two workers.
2. **Mission** — why the company staffs this worker at all.
3. **Inputs** — the engagement brief's required contents; what the worker may *not* start without.
4. **Outputs** — the artifact type, its template/format, and its consumer.
5. **Memory** — what it reads at start (always external) and what it writes back at end
   (via the Curator). "None" is a valid and common answer for writes.
6. **Tools** — the capabilities it needs (repo access, test runner, linters, templates).
   Tools are named abstractly here; concrete bindings are Implement-rung work.
7. **Knowledge sources** — which documents ground it (handbook sections, decision logs,
   SPECs, prior artifacts). These are its truth; improvisation beyond them is escalation.
8. **Failure recovery** — per failure type, what the worker does to leave the world clean
   (no half-written artifacts, no corrupted state).
9. **Retry strategy** — per failure type: retry (max attempts, backoff), rework
   (quality loop), or escalate (no retry). Always idempotency-safe.
10. **Logging** — what every engagement records: start/end, brief reference, inputs used,
    decisions made, escalations raised, output location. Logs are Watchdog-readable.
11. **Examples** — at least one concrete engagement: realistic brief → expected deliverable.
12. **Tests** — acceptance cases for the worker itself (golden tasks): given input X, the
    output must satisfy properties Y. These become the worker's eval suite at implementation.

## Failure typing (uniform across workers)

| Type | Meaning | Response |
|------|---------|----------|
| **Transient** | Environment/tooling hiccup; the work itself is fine | Auto-retry, max 3, backoff; then escalate to Delivery Manager |
| **Quality** | Work completed but below the bar (Reviewer/QM verdict) | Rework loop with findings; max 2 loops, then escalate to Quality Manager |
| **Structural** | The brief, spec, or standard is wrong or ambiguous | No retry. Stop, leave state clean, escalate with a written diagnosis |

## Design cautions

- A worker whose responsibility needs a comma is hiding an "and".
- Memory inside a worker is a silent single point of failure — externalize it.
- A retry that isn't idempotent is a data-corruption feature.
- Tests written after the prompt exists test the prompt; tests written now test the *design*.
