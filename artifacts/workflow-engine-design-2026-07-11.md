# Workflow Engine Design

**Project:** ContentOS
**Designer:** Chief Software Architect (CTO)
**Date:** 2026-07-11
**Base documents:** [Worker System](worker-system-design-2026-07-11.md) · [Executive & Management](executive-management-design-2026-07-11.md) · [Organization Design](organization-design-2026-07-11.md) (all Approved)
**Status:** Approved

---

## 1. Executive Summary

The Workflow Engine is the runtime of the company: every unit of work is a **task** moving
through a closed state machine, driven by **append-only events**, executed by
Worker-Contract engagements, gated by approvals derived from the decision-rights matrix,
and watched end-to-end. Three choices define it:

1. **Event sourcing.** The event log is the system of record; all state (including the
   orchestrator's current snapshot) is derived and replayable. This resolves ARF-05
   (no audit trail) by construction and is declared as REV-8.
2. **Idempotency end-to-end.** Briefs are immutable snapshots, artifact writes are
   atomic, one writer per artifact — so retries and crash recovery are safe by design,
   not by care.
3. **Autonomy as the default.** Human intervention is a **closed list of eight points**
   (§12); every transition not on that list runs without a human. This is the engine-level
   expression of the autonomization trajectory.

The engine gives runtime semantics to what earlier phases designed; it invents no new
authority. Today's `contentos.py` phase-gate runner is the embryo of this engine; the
Implement rung grows it under ARF-03/04/05/07's tickets.

## 2. Task Lifecycle

```
                                    ┌────────────┐
                                    ▼            │ resume
 created ─▶ briefed ─▶ queued ─▶ running ─▶ delivered ─▶ in-review ─▶ done ✓
              │           │        │  ▲            (park)   │    ▲
              │           ▼        │  └── rework ◀──────────┘    │
              │        blocked ────┘      (max 2)                │
              │        (deps/approval)                           │
              │           │              awaiting-approval ──────┘
              ▼           ▼                    │ timeout: escalate
          cancelled ✗   failed ✗ ◀─────────────┘ (denied / exhausted)
                                   parked ⏸ ─▶ queued (resume) / cancelled (expire)
```

| State | Entry condition | Exits | Owner |
|-------|----------------|-------|-------|
| `created` | Authorized role registers a need | → briefed, cancelled | Delivery Manager |
| `briefed` | Brief complete per Worker Contract (inputs verified, authority envelope, expected artifact, gate criteria) | → queued, cancelled | Delivery Manager |
| `queued` | Dependencies satisfied or none; awaiting capacity | → running, blocked, cancelled | Engine (scheduler) |
| `blocked` | Hard dependency unmet or approval pending | → queued (unblocked), failed (dependency failed + no re-plan), cancelled | Engine; re-plan: Delivery Manager |
| `running` | Worker has capacity; engagement started | → delivered, parked (declared pause), failed (retries exhausted) | The worker |
| `delivered` | Artifact + log produced atomically | → in-review | Engine |
| `in-review` | Gate evaluation begins (Reviewer and/or Quality Manager per decision rights) | → done (pass, no approval needed), awaiting-approval (pass, approval-gated), rework (quality fail) | Reviewer / Quality Manager |
| `rework` | Quality verdict with findings; loop count < 2 | → running (same brief + findings) | The worker |
| `awaiting-approval` | Gate passed; transition is on the approval table (§5) | → done (approved), failed (denied with reason), escalation on timeout | The named approver |
| `parked` ⏸ | Declared pause with dated resume note (e.g. stakeholder unavailable) | → queued (resume), cancelled (expiry) | Delivery Manager |
| `done` ✓ | Terminal. Artifact indexed by Curator; learnings written | — | Knowledge Curator (post-state) |
| `failed` ✗ | Terminal. Retries/rework/approval exhausted or denied; diagnosis attached | — | Delivery Manager (post-mortem routing) |
| `cancelled` ✗ | Terminal. Authorized cancellation with reason | — | Delivery Manager (record) |

Closed-machine check: 13 states, every non-terminal state has ≥ 1 exit, every state has an
owner, three terminals (`done`, `failed`, `cancelled`).

## 3. Delegation

- **Who creates tasks:** CEO (anything), executives (within their department), managers
  (within approved priorities), the engine itself (system tasks: retries, doc-bugs from
  drift reports, alert follow-ups). Workers do **not** create tasks — they escalate, and
  escalations may *become* tasks via a manager.
- **The brief contract** (immutable snapshot at `briefed`): objective; required inputs
  (verified present); knowledge sources; expected artifact + template; gate criteria;
  authority envelope (what the worker may decide, spend ceiling = zero unless stated);
  owner and SLA.
- **Authority travels with the brief.** The worker acts under the delegator's authority
  *within the envelope*; anything outside it is a structural escalation. Delegation never
  transfers a decision right — the matrix owner still owns the decision the brief serves.
- **One task, one worker, one artifact.** Fan-out means sibling tasks under a parent, not
  a shared task.

## 4. Scheduling

- **Ordering:** priority class (CEO ranking) → SLA pressure (closest deadline first) →
  dependency criticality (unblocks the most downstream work) → FIFO.
- **WIP limits:** one active engagement per worker instance (engagement-scoped by
  contract); per-role concurrency is a capacity setting owned by the Delivery Manager.
- **SLA timers per state:** `queued` and `blocked` > 3 business days → Watchdog stall
  alert; `awaiting-approval` per the approval table (§5); `parked` > its resume date →
  alert; `running` heartbeat-monitored (OQ-12).
- **Preemption:** only two causes — a CEO priority override (recorded) or a security
  incident (Security authority). Preempted tasks park cleanly at a safe point; no mid-write
  aborts.

## 5. Approvals

Approval-gated transitions, derived from the decision-rights matrix — the engine adds no
new approvers:

| Transition | Approver | Timeout → behavior |
|------------|----------|--------------------|
| Phase gate advance | Stakeholder/CEO | 48h reminder; +48h → Watchdog escalation (stall) |
| Out-of-envelope spend; budget totals | CEO | 48h; blocks dependent tasks meanwhile |
| MAJOR release promotion | CEO | 48h |
| Security exception | CEO countersign (Security proposes) | Hours — incident SLA |
| Merge of a change | Reviewer (this *is* the in-review gate) | 24h review SLA |
| SPEC approval | Owner + implementer per review process | 48h |

- Approvals are **events**: who, when, what, verdict, reason — replayable like everything.
- A denial is not a dead end: the task moves to `failed` with the reason, and the
  Delivery Manager routes a follow-up (rework task, re-scope, or drop).

**Approval routing tree:**

```
transition requests approval
├─ is it money? ──────────────► out-of-envelope or totals? → CEO
│                               within envelope? → no approval (owner already decided)
├─ is it a phase gate? ───────► Stakeholder/CEO
├─ is it a release? ──────────► MAJOR → CEO · MINOR/PATCH → automated gate only
├─ is it a security exception?► Security proposes → CEO countersigns
├─ is it a merge? ────────────► Reviewer (independence rule: never own work)
└─ is it a SPEC? ─────────────► owning role + one implementer
```

## 6. Retries

Inherits Phase 4 failure typing; the engine supplies the machinery:

- **Transient:** engine-initiated, automatic. Max 3 attempts, exponential backoff
  (1×, 4×, 16× base interval). Attempt counters are *derived from the event log* — no
  separate mutable retry state to corrupt.
- **Quality:** Quality-Manager-initiated rework loop, max 2, same brief + findings
  appended (the brief snapshot is never mutated; findings ride as addenda events).
- **Structural:** never retried. The task fails or re-plans; the diagnosis becomes input
  to a new, corrected brief.
- **Idempotency safeguards:** engagement IDs are stable across retries; artifact writes
  are atomic full replacements keyed by engagement ID; side effects (notifications,
  budget reservations) are keyed to the engagement ID so re-fires deduplicate.

**Failure handling tree:**

```
task failed while running
├─ transient? (env/tooling; work itself sound)
│    ├─ attempts < 3 → auto-retry with backoff
│    └─ attempts = 3 → escalate to Delivery Manager → re-queue | park | fail
├─ quality? (gate verdict below bar)
│    ├─ rework loops < 2 → rework with findings
│    └─ loops = 2 → Quality Manager arbitrates → targeted rework | fail | standard review
└─ structural? (brief/spec/standard wrong)
     └─ no retry → stop clean → written diagnosis → owner of the broken thing:
           brief → Delivery Manager · SPEC → CTO · standard → CTO · priority → CEO
```

## 7. Recovery

- **The event log is the recovery mechanism.** Current state = replay of the append-only
  log. A crashed engine restarts by replaying; it never trusts an in-memory picture.
- **Orphan detection:** `running` tasks whose worker heartbeat lapses (threshold per
  OQ-12) → `interrupted` event → re-queued. Safe because delivery is atomic: either the
  artifact landed (task is `delivered` on replay) or it didn't (re-run is clean).
- **Parked tasks** carry dated resume notes; the scheduler wakes them; expiry cancels
  with a record.
- **Corruption:** a snapshot that disagrees with the log is discarded — the log wins. A
  *log* integrity failure is a security-grade incident (Security + Platform), recovered
  from the last verified backup.
- **Manual recovery is last resort and on the record:** a CEO-authorized `correction`
  event states what was wrong and what was asserted instead. History is never edited;
  corrections are appended.

## 8. Parallel Execution

- **Parallel by default:** tasks with no shared artifacts and no dependency edges run
  concurrently.
- **Single-writer rule:** at most one active task may write a given artifact path;
  enforced at scheduling (second writer queues behind the first, with a warning event).
- **Conflict prevention by construction:** briefs snapshot their inputs (immutable);
  work happens on per-task branches; integration happens only through the gate (review →
  merge). There is no shared mutable state to fight over, so there is no merge-conflict
  resolution machinery to design.
- **Fan-out/fan-in:** a parent task spawns sibling subtasks (each single-artifact) and
  completes only when its join dependency is satisfied (§9).

## 9. Dependencies

- Declared in the brief: `depends-on: [task-ids]`, typed **hard** (blocks) or **soft**
  (warns).
- **DAG discipline:** cycles are rejected at task creation — the engine refuses the brief.
- Hard-dependency failure propagates: dependents move to `blocked` with cause; the
  Delivery Manager re-plans (new upstream task, re-scope, or cascade-cancel with record).
- Soft dependencies never block; they attach a warning event the worker sees in the brief.

## 10. Event Handling

- **Taxonomy:** `task.*` (state transitions), `gate.*` (verdicts, findings),
  `approval.*` (requests, grants, denials, timeouts), `escalation.*`,
  `alert.*` (Watchdog), `correction.*` (manual recovery), `system.*` (engine start/stop,
  replay).
- **Shape:** `{event-id, timestamp, actor (role + instance/version), task-id,
  from-state, to-state, cause, evidence-ref}` — append-only, immutable, totally ordered
  per task.
- **Subscribers:** Watchdog (everything); Knowledge Curator (`task.done`, `gate.*`,
  decisions); Delivery Manager (queue/stall classes); Quality Manager (`gate.*`,
  rework rates); CFO (budget-relevant `approval.*`).
- **Delivery guarantee:** at-least-once, consumers idempotent by event-id — consistent
  with the engine-wide idempotency stance.

## 11. Monitoring

All metrics are event-derived; nothing self-reports.

| Metric | Source events | Watcher | Alert threshold |
|--------|--------------|---------|-----------------|
| Cycle time (briefed→done) | `task.*` | COO | Trend regression 2 sprints |
| Queue depth / stalls | `task.queued/blocked` | Delivery Manager | > 3 business days stalled |
| Retry rate (transient) | `task.retry` | Platform Engineer | > 20% of engagements |
| Rework rate (quality) | `gate.rework` | Quality Manager | > 20% first-pass failure |
| Approval latency | `approval.*` | Watchdog → CEO | > 48h (the CEO's own KPI) |
| Escalation frequency by type | `escalation.*` | COO / CTO | Recurrence of same class 3× |
| SLA breaches | timers vs. events | Watchdog | Any critical unacked 1h |

## 12. Human Intervention Points

The **closed list**. Anything not here is autonomous by design. Each entry: why a machine
cannot decide it.

| # | Point (transition) | Human | Why not a machine | SLA |
|---|--------------------|-------|--------------------|-----|
| 1 | Phase gate approval | CEO | Accountability for direction; the gate *is* the human contract | 48h |
| 2 | Out-of-envelope spend / budget totals | CEO | Fiduciary accountability (ASM-1: no autonomous banking) | 48h |
| 3 | MAJOR release promotion | CEO | Public-promise change; external accountability | 48h |
| 4 | Security incident command + exception countersign | Security (human) + CEO | Legal exposure; adversarial judgment | Hours |
| 5 | External commitments & signatures | CEO | Legal capacity is human-only | Per case |
| 6 | Terminal arbitration of exhausted escalations | CEO | The DAG's root must be a accountable judgment | 48h |
| 7 | Manual recovery authorization (`correction` events) | CEO | Overriding the system of record needs the terminal authority | On demand |
| 8 | Discovery interviews (human as *source*) | Stakeholder | The knowledge lives in the human; not a decision but an input dependency | 2-week park rule |

**Escalation decision tree** (engine view — who resolves what):

```
escalation raised by a worker/system
├─ blocked > SLA (dependency, capacity) ─────────► Delivery Manager
│      └─ priority conflict? ────────────────────► CEO (point 6 if contested)
├─ quality dispute (verdict contested) ──────────► Quality Manager
│      └─ standard itself wrong? ────────────────► CTO (ADR)
├─ structural (brief/SPEC/standard wrong) ───────► owner: DM / CTO / CTO
│      └─ business consequences? ────────────────► CEO
├─ security anomaly ─────────────────────────────► Security (human) — direct line
│      └─ legal/customer impact? ────────────────► CEO immediately
└─ engine malfunction ───────────────────────────► Platform Engineer
       └─ event-log integrity? ──────────────────► Security + Platform (incident)
```

## 13. Revisions and Consistency

- **REV-8 — Event log becomes the system of record.** The orchestrator's `.state.json`
  snapshot is demoted to a derived cache; truth is the append-only event log, replayable.
  *Touches:* orchestrator design (ARF-05 resolved by design; implementation ticket
  remains); Phase 2 Pipeline Orchestrator spec (Outputs gain the event stream — already
  anticipated there).
- **Consistency confirmations:** Worker Contract honored (states `running/delivered/rework`
  map 1:1 to engagement semantics; briefs immutable; failure typing identical). Decision
  rights honored (§5 derives every approver from the matrix; no new authorities). Escalation
  map honored (§12 tree terminates at CEO; Security direct line preserved). Human points
  ⊆ the autonomization trajectory's mandatory-human set — no new human dependencies added.

## 14. Open Questions

1. **OQ-11:** Event log storage — JSONL files in-repo, git-native (commits as events), or
   external store? Durability vs. simplicity. → ADR at Implement (with ARF-03/05 tickets).
2. **OQ-12:** Heartbeat mechanism for long-running agent engagements (what signal, what
   threshold before orphan-declaring)? → ADR at Implement.
3. **OQ-13:** Approval surface for a solo founder — CLI (`contentos approve`), GitHub PR
   review, or chat? Must record identity + timestamp either way. → decide with ARF-04's
   evidence SPEC.

---

### Sign-off
- **Designer:** Chief Software Architect (CTO) · 2026-07-11
- **Approved by:** Stakeholder (Liliana) · 2026-07-11

> On approval, this design becomes the specification base for the engine's implementation
> SPECs in the Implement rung — ARF-03/04/05/07 are its first tickets.
