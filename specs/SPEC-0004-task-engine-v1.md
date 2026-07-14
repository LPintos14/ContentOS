# SPEC-0004: Task Engine v1 (Milestone M4)

| Field | Value |
|-------|-------|
| **Status** | Approved |
| **Revision** | 1 |
| **Owner** | CTO |
| **Date** | 2026-07-13 |
| **Related** | Roadmap M4 (approved), [Workflow Engine Design](../artifacts/workflow-engine-design-2026-07-11.md), ARF-07, OQ-12 ([ADR-0006](../docs/decisions/adr/0006-heartbeat-by-event-recency.md)), OQ-13 ([ADR-0007](../docs/decisions/adr/0007-cli-as-approval-surface.md)) |

> Approval basis: the stakeholder-approved roadmap defines M4's charter with an explicit
> v1 boundary. This SPEC implements the approved Workflow Engine design's task lifecycle;
> it invents no new semantics.

## 1. Summary

The Workflow Engine's 13-state task lifecycle becomes runtime: tasks are created with
briefs (the ARF-07 execution contract), move through their states via CLI commands, and
every transition is an event on a dedicated stream (`logs/events/tasks.jsonl`). Typed
retries, rework loops, approval timeouts (escalate — never auto-approve), dependency
DAG validation, park/resume by date, and WIP limits all run as designed.

**v1 boundary (scope cap, per the roadmap):** no fan-out/fan-in, no cross-machine
workers, no preemption — each has its v2 trigger in the growth plan.

## 2. Requirements

- **FR-1** Task stream: `logs/events/tasks.jsonl` per instance (ADR-0004 one-file-per-stream).
- **FR-2** The brief is the execution contract (ARF-07): `objective`, `worker`,
  `inputs[]`, `artifact`, `approval` (bool), `priority`, `sla_hours`, `depends_on[]`.
  Retry policy is fixed by the Worker Contract: transient ×3, rework ×2.
- **FR-3** States and transitions exactly per the approved lifecycle (13 states, three
  terminals); invalid transitions are refused with the allowed set named.
- **FR-4** Commands: `task create|brief|queue|start|deliver|verdict|approve|deny|fail|`
  `park|resume|cancel|list|next|show`.
- **FR-5** Dependencies: `depends_on` forms a DAG — cycles rejected **at create**;
  `queue` moves to `blocked` while hard deps are not `done`.
- **FR-6** Typed failures: `fail --type transient` auto-requeues up to 3 attempts, the
  4th emits an `escalation` event and blocks pending a human decision; `--type
  structural` never retries — escalation + `failed` with the diagnosis.
- **FR-7** Quality loop: `verdict --fail` sends to `rework` (max 2); the 3rd failing
  verdict emits escalation and fails the task.
- **FR-8** Approvals per ADR-0007: `verdict --pass` routes to `awaiting-approval` when
  the brief demands it; timeout past `sla_hours` emits a one-time `escalation` event on
  read — **never auto-approves**.
- **FR-9** Park/resume: `park --until <date> --note`; parked tasks past their date
  auto-resume to `queued` on read (detection-on-read, ADR-0006 pattern).
- **FR-10** Liveness per ADR-0006: `running` tasks with no event within
  `heartbeat_hours` (default 24) are flagged `STALE` on read; `task heartbeat <id>`
  refreshes.
- **FR-11** Scheduler v1: `task list` orders by priority → SLA pressure → FIFO;
  `task next` recommends; `start` enforces WIP = 1 running task per worker.
- **NFR-1** Zero dependencies; **NFR-2** all timers are detection-on-read (no daemons).

## 3. Acceptance criteria

- [ ] AC-1 A fixture task walks create→brief→queue→start→deliver→verdict(pass)→
      approve→done emitting exactly the designed event sequence (golden test).
- [ ] AC-2 Transient failure auto-requeues ×3; the 4th failure emits `escalation` and
      blocks — no infinite retry (test).
- [ ] AC-3 An `awaiting-approval` task past its SLA emits `escalation` exactly once and
      remains unapproved (test).
- [ ] AC-4 A dependency cycle is rejected at creation (test).
- [ ] AC-5 A parked task past its resume date returns to `queued` on read (test).
- [ ] AC-6 WIP: a second `start` for the same worker is refused while one runs (test).
- [ ] AC-7 The 3rd failing verdict fails the task with escalation (rework cap) (test).
- [ ] AC-8 Prior suite green; battery clean.

## 4. Rollback & migration

- **Rollback:** revert the PR — the task engine is additive CLI surface over the event
  core; phase-gate operation is untouched. Task streams already written remain valid
  history.
- **Migration:** none (new stream; no existing task data).

## 5. Rollout & metrics

Single PR (`feat/m4-task-engine`) → CI green → stakeholder approval → merge. Success
metric: the first real engagement (M5's prompt work) can be driven as tasks.
