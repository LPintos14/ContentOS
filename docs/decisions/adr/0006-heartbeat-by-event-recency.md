# ADR-0006: Heartbeat by event recency, detection on read

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-13 |
| **Deciders** | CTO; Stakeholder (via approved roadmap M4) |
| **Owner** | CTO |
| **Supersedes** | — |
| **Related** | [SPEC-0004](../../../specs/SPEC-0004-task-engine-v1.md), OQ-12, [Workflow Engine Design](../../../artifacts/workflow-engine-design-2026-07-11.md) §7 |

## Context

The engine design requires orphan detection: `running` tasks whose worker vanished must
be noticed (OQ-12 left the mechanism open). Candidates: a background daemon pinging
workers, worker-pushed heartbeat messages, or liveness inferred from the event stream.

## Decision

**Liveness = event recency; detection happens on read.** Any event on a task refreshes
its liveness clock; an explicit `task heartbeat <id>` exists for long engagements with
nothing else to report. A `running` task with no event within `heartbeat_hours`
(default 24, configurable per pipeline) is flagged **STALE** by every read surface
(`task list`, `task show`); declaring it orphaned is an explicit human/agent act
(re-queue, park, or fail) — the engine never kills work silently.

No daemon exists: timers (staleness, approval SLAs, park expiry) are all evaluated when
someone reads, which at current scale is every working session — and becomes the
Watchdog's polling loop in M7 without any redesign.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **A. Event-recency + detection-on-read (chosen)** | Zero new machinery; the event log already is the signal; Watchdog (M7) inherits it as-is | Detection latency = read frequency (acceptable: solo scale now, Watchdog polling later) |
| B. Background daemon | Real-time detection | A process to run, monitor, and recover — infrastructure the boring-first stance defers until a trigger fires |
| C. Worker-pushed heartbeat channel | Precise liveness | A second communication channel beside the event log — two sources of truth for "alive" |

## Consequences

- **Positive:** liveness is derived from the system of record; STALE is observable and
  auditable like everything else; M7 gets its stall-alert input for free.
- **Trade-offs:** an unread instance detects nothing — mitigated by M7's scheduled
  Watchdog runs; until then, the human's daily session is the clock.
- **Follow-ups:** heartbeat threshold joins the instance configuration; cross-machine
  workers (v2 trigger) revisit push-based liveness.

## Compliance

SPEC-0004's FR-10 test plants a stale task and asserts the flag; OQ-12 is closed.
