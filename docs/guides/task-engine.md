# Task Engine Guide

> How to drive work through the 13-state task lifecycle (SPEC-0004 / milestone M4).
> Tasks live per instance, on their own event stream (`logs/events/tasks.jsonl`).

## The execution contract (the brief)

A task may not start until its brief carries the contract (ARF-07):

| Field | Set by | Meaning |
|-------|--------|---------|
| `objective` | `create --objective` | What exists when this task is done |
| `worker` | `brief --worker` | The role engaged (one running task per worker) |
| `artifact` | `brief --artifact` | The one deliverable |
| `inputs` | `brief --inputs` | What the worker may not start without |
| `approval` | `brief --approval true` | Route through stakeholder approval after a passing verdict |
| `priority` / `sla_hours` | flags | Scheduling order / timeout clocks |
| `depends_on` | `create --depends-on a,b` | Hard dependencies (DAG — cycles rejected at create) |

Retry policy is fixed by the Worker Contract: transient ×3, rework ×2 — not per-brief.

## The happy path

```bash
task create spec-42 --objective "Implement SPEC-0042" --priority 10
task brief  spec-42 --worker engineer --artifact "PR" --approval true --sla-hours 48
task queue  spec-42          # -> queued (or blocked while depends_on aren't done)
task start  spec-42          # -> running (refused if the worker is busy — WIP 1)
task deliver spec-42 --artifact "PR #7"     # -> in-review
task verdict spec-42 --result pass          # -> awaiting-approval (brief said so)
task approve spec-42                        # -> done  (actor + timestamp recorded)
```

`task list` / `task next` / `task show <id>` read the world — and **reading enforces the
clocks** (detection-on-read, ADR-0006):

- parked tasks past `--until` auto-resume to queued;
- `awaiting-approval` past its SLA emits a one-time **escalation — never an auto-approval**;
- running tasks silent longer than `heartbeat_hours` (default 24) show **[STALE]**;
  refresh with `task heartbeat <id>`, or decide: re-queue, park, or fail.

## When things go wrong

```bash
task verdict spec-42 --result fail --findings review.md   # -> rework (max 2 loops)
task fail    spec-42 --type transient --reason "CI flake" # auto-requeue, max 3 attempts
task fail    spec-42 --type structural --reason "spec contradicts ADR-0004"
                                     # -> failed + escalation; structural NEVER retries
task park    spec-42 --until 2026-08-01 --note "waiting on stakeholder interview"
task cancel  spec-42 --reason "superseded by spec-43"
```

Every exhausted limit (3 transient retries, 2 rework loops, an approval SLA) emits an
`escalation` event with its reason — the human decides; the engine never decides for you.

## v1 boundary

No fan-out/fan-in, no cross-machine workers, no preemption — each has its trigger in the
[growth plan](../../artifacts/infrastructure-design-2026-07-11.md). Configuration:
`heartbeat_hours` and `tasks_file` in `pipeline.json`; identity via `CONTENTOS_ACTOR`.
