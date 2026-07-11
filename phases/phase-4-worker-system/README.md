# Phase 4 — Worker System

**Rung:** Design · **Produces:** `Worker System Design` · **Self-Review:** required

Design **every Worker Agent** in the organization to agent-grade depth: not just what the
role does (Phase 2), but how the agent operates — memory, tools, knowledge sources,
failure recovery, retries, logging, examples, and tests. This is the last stop before
workers become implementable prompt specs.

> **Never assign multiple responsibilities to one worker.** One worker, one
> responsibility — if a worker needs "and", it is two workers.

---

## The Documents

| File | Role |
|------|------|
| [`SYSTEM-PROMPT.md`](SYSTEM-PROMPT.md) | The worker-system designer role, layered on the [master prompt](../../prompts/master-prompt.md). |
| [`DESIGN-GUIDE.md`](DESIGN-GUIDE.md) | The 12 worker attributes, the common Worker Contract, and the statelessness rule. |
| [`REPORT-TEMPLATE.md`](REPORT-TEMPLATE.md) | The Worker System Design format. |
| [`phase.json`](phase.json) | Manifest — opts into the [Self-Review gate](../../prompts/self-review.md). |

## How to Run This Phase

1. **Load the roles.** Master prompt in force; layer `SYSTEM-PROMPT.md` on top.
2. **Start from the organization of record.** Every Worker-layer role in the approved
   designs (Phases 2–3) must be covered; workers not yet needed are declared, not designed.
3. **Test single responsibility first.** For each worker, state its responsibility in one
   sentence with no "and". Split anything that fails.
4. **Specify all 12 attributes** per worker, under the common Worker Contract.
5. **Run the [Self-Review](../../prompts/self-review.md)** loop until production quality,
   then seek approval.

## Exit Criteria

- [ ] Every Worker-layer role in the organization of record is designed (or explicitly
      declared future, with its trigger).
- [ ] Every worker has exactly one responsibility — stated without "and".
- [ ] Every worker defines all 12 attributes — no placeholders.
- [ ] Every worker's failure recovery and retry strategy are typed and idempotency-safe.
- [ ] Every worker has concrete examples and testable acceptance cases.
- [ ] Nothing was implemented — the deliverable is design only.
- [ ] The Worker System Design exists in `artifacts/` and is approved.

## What This Phase Must Not Do

- ❌ Implement anything — no prompts written, no tools built, no code.
- ❌ Allow a multi-responsibility worker through ("it's efficient" is how monoliths start).
- ❌ Give a worker private memory that survives engagements — memory belongs to the
      Knowledge layer.
