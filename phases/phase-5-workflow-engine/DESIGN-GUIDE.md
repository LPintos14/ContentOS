# Phase 5 — Workflow Engine Design Guide

How to design each of the 11 aspects, and the discipline that keeps the engine honest.

---

## Design order

Design the **task lifecycle first** — it is the spine. Every other aspect attaches to it:
delegation creates tasks, scheduling orders them, approvals gate transitions, retries and
recovery handle failed transitions, parallelism and dependencies relate tasks, events
record transitions, monitoring reads events, and human points are marked transitions.

## The 11 aspects — what each must answer

1. **Task lifecycle** — the closed state machine: states, entry conditions, transitions,
   owning role per state, terminal states. Include the diagram.
2. **Delegation** — how work becomes a task and a task becomes someone's engagement:
   who may create, who assigns, what a brief must contain (per the Worker Contract),
   and how authority travels with the brief.
3. **Scheduling** — how queued tasks are ordered: priority source, WIP limits per worker,
   SLA timers, and what preempts what.
4. **Approvals** — which transitions require approval, by whom (from the decision-rights
   matrix), how approvals are requested/recorded, and the timeout behavior (per the
   CEO's 48h decide-or-delegate rule).
5. **Retries** — per failure type: who initiates, attempt limits, backoff, and where
   retry state lives. Must be idempotency-safe.
6. **Recovery** — crash/corruption behavior: event-log replay, parked-task resumption,
   orphan detection (tasks whose worker vanished), and manual recovery as last resort.
7. **Parallel execution** — what runs concurrently by default, the single-writer rule
   per artifact, and conflict prevention (not resolution — design so conflicts cannot occur).
8. **Dependencies** — how tasks declare depends-on, the DAG discipline (no cycles),
   what blocks and what merely warns, and dependency-failure propagation.
9. **Event handling** — the event taxonomy, append-only recording (actor, timestamp,
   cause), subscribers per event class, and delivery guarantees.
10. **Monitoring** — the metrics derived from events (cycle time, queue depth, retry
    rates, SLA breaches), who watches which, and alert thresholds (Watchdog wiring).
11. **Human intervention points** — the closed list: each entry names the transition,
    the human role, the justification why a machine cannot decide, and the SLA.

## Required decision trees

At minimum, as ASCII trees:

- **Failure handling** — from "task failed" to retry/rework/escalate/park.
- **Approval routing** — from "transition needs approval" to the specific approver.
- **Escalation** — from "worker escalates" to the resolving role.

## Disciplines

- **No state without an owner.** "The system" is not an owner; a role is.
- **No transition without an event.** If it isn't in the log, it didn't happen.
- **Replayability is the recovery strategy.** If replaying the log cannot reconstruct
  state, the design is wrong.
- **Idempotency end-to-end.** A retried task must not double-produce artifacts, doubly
  consume budget, or re-fire side effects.
- **Concurrency by construction.** Prefer designs where conflicts are impossible
  (single-writer, immutable artifacts) over locking and merging.
- **Fewest possible human points, but no fewer.** Each one is a deliberate, justified,
  SLA-bound exception to autonomy.
