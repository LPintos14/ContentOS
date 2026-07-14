# ContentOS Orchestrator

The orchestrator turns ContentOS from a set of documents into a **self-governing
pipeline**. It knows the order of phases, enforces each phase's exit gate, and refuses to
let a project advance until the current rung of the methodology is genuinely satisfied.

It deliberately does **not** run the AI for you. The AI does the thinking (guided by each
phase's `SYSTEM-PROMPT.md` and script); the orchestrator holds the state and the gates.

---

## The pieces

| File | Role |
|------|------|
| [`pipeline.json`](pipeline.json) | The ordered list of phases. Adding a phase = one entry here. |
| `phases/*/phase.json` | Per-phase manifest, validated against the published [plugin contract](schemas/phase.schema.json). |
| [`contentos.py`](contentos.py) | The CLI. Zero dependencies. |
| [`eventstore.py`](eventstore.py) | The `EventStore` interface (REV-11a) + JSONL backend ([ADR-0004](../docs/decisions/adr/0004-event-log-storage-and-interface.md)). |
| [`gates.py`](gates.py) | Gate logic — pure functions. |
| [`core.py`](core.py) | The reducer: state is derived by replaying the event log. |
| [`tasks.py`](tasks.py) | Task engine v1 — the 13-state lifecycle, typed retries, detection-on-read clocks ([guide](../docs/guides/task-engine.md)). |
| `../logs/events/phase-gates.jsonl` | **The system of record** — append-only events (actor, timestamp, cause, evidence). Committed. |
| `.state.json` | Derived cache for inspection. Never read as truth — the log wins. Gitignored. |
| `pipeline.json` → `self_review` | The shared [Self-Review gate](../prompts/self-review.md) checks, applied to any phase with `self_review: true`. |

---

## The loop

```
        ┌─────────────────────────────────────────────┐
        │  Load phase role  →  run the interview/work  │
        └───────────────────────┬─────────────────────┘
                                 ▼
        ┌─────────────────────────────────────────────┐
        │  Produce the phase artifact (from template)  │
        └───────────────────────┬─────────────────────┘
                                 ▼
        ┌─────────────────────────────────────────────┐
        │  Satisfy exit criteria  +  get approval      │
        └───────────────────────┬─────────────────────┘
                                 ▼
                    gate passes? ──no──► keep working
                                 │yes
                                 ▼
                        advance to next phase
```

## Driving it

```bash
cd ContentOS/orchestrator

python contentos.py status                       # where am I, and what does the gate need?
python contentos.py check report-generated       # mark an exit criterion satisfied
python contentos.py check sr-docs-updated \
    --evidence ../artifacts/self-review-...md    # self-review checks REQUIRE evidence
python contentos.py approve                      # record stakeholder sign-off
python contentos.py advance                      # move on — only if the gate passes
```

`advance` is the enforcement point: it will refuse while any required criterion is
unchecked or approval is missing. That is what makes the workflow "run itself" without
skipping rungs.

**Every command is an event.** State changes append to the log with actor
(`CONTENTOS_ACTOR` or the OS user), UTC timestamp, cause, and evidence; current state is
replayed from the log on every run. Deleting the snapshot cache changes nothing. A
legacy `.state.json` from before M2 is imported automatically as a single `migration`
event on first use — no manual steps.

## Instances (SPEC-0003)

One framework serves many projects. `contentos.py init <path> --project <name>` creates
an instance (manifest, event log, artifacts, git repo); `CONTENTOS_PROJECT_ROOT` selects
which instance commands operate on (default: this repo — instance #0). Instances pin a
framework version; `status` warns on pin/runtime mismatch (ADR-0005). Full walkthrough:
[Using ContentOS on a project](../docs/guides/using-contentos-on-a-project.md).

## The Self-Review gate

Build phases (1 onward) opt in with `"self_review": true` in their `phase.json`. When they do,
the runner appends the shared [Self-Review](../prompts/self-review.md) checks (defined once
in `pipeline.json` → `self_review.checks`) to that phase's gate. The phase cannot advance
until **both** its own exit criteria **and** every self-review check is satisfied.

Discovery-style phases (e.g. Phase -1) set `"self_review": false` and are gated only by
their own exit criteria. `status` shows the self-review checklist only when it applies.

## Adding the next phase

1. Create `phases/<folder>/` with its `SYSTEM-PROMPT.md`, script, `REPORT-TEMPLATE.md`,
   and a `phase.json`.
2. Append an entry to `pipeline.json` in order.
3. Point the previous phase's `next` at the new phase id.

The runner picks it up automatically — no code changes needed.

> Zero dependencies: standard-library Python 3 only. No install step.
