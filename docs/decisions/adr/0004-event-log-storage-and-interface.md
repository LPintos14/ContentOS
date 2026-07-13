# ADR-0004: Event log storage and the event-store interface

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-11 |
| **Deciders** | CTO; Stakeholder (via approved roadmap M2 + enterprise review REV-11a) |
| **Owner** | CTO |
| **Supersedes** | — |
| **Related** | [SPEC-0002](../../../specs/SPEC-0002-event-sourced-core.md), REV-8, REV-11a, OQ-11, OQ-17, FA-08, [Workflow Engine Design](../../../artifacts/workflow-engine-design-2026-07-11.md) |

## Context

REV-8 made the event log the system of record; three questions remained open: storage
medium (OQ-11), committed vs. gitignored (OQ-17), and — from the enterprise review
(REV-11a) — the requirement that storage live behind an interface so the backend can
swap at scale without redesign. FA-08 recorded that the current local-only snapshot
violates the RPO commitment for orchestrator state.

## Decision

1. **Medium: JSONL files**, one file per stream, starting with
   `logs/events/phase-gates.jsonl`. `logs/` becomes a top-level directory (declared for
   instance repos by the approved Infrastructure Design §4; the framework repo is
   instance #0 until M3).
2. **Committed to the repository.** Events are history; history belongs in git — this
   resolves OQ-17 in favor of auditability and closes FA-08 (state gains git's RPO).
   The noisier history is accepted at current scale; instance separation (M3) moves the
   noise to instance repos.
3. **Behind the `EventStore` interface** (`append`, `replay`) per REV-11a. The JSONL
   backend is implementation #1; the database trigger (Infrastructure §17: > 3 concurrent
   writers or replay > 60 s) activates a backend swap ADR, not a redesign.
4. **The snapshot (`.state.json`) is a derived cache** — written for inspection, never
   read as truth, still gitignored. The log wins, always.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **A. Committed JSONL behind interface (chosen)** | Durable (git RPO), auditable, replayable, zero deps, swap-ready | Commit noise (accepted; bounded by M3) |
| B. Gitignored JSONL + quarterly archives | Clean history | State unprotected between archives — FA-08 persists; audit trail escapable by deletion |
| C. SQLite now | Queries, concurrency | A database serving no current workload; violates boring-first; still needs the interface anyway |
| D. Git commits *as* events | No new files | Conflates work history with workflow history; unreadable at task-engine granularity (M4) |

## Consequences

- **Positive:** ARF-05 closed in implementation, not just design; FA-08's exception
  retires early (M2, its expiry milestone); replay is the recovery mechanism the engine
  design promised.
- **Trade-offs:** event commits ride along with work commits (push discipline covers the
  gap between them, per the DR design).
- **Follow-ups:** M4 adds task-stream files; M7's Watchdog consumes `replay`; the
  subscribe capability joins the interface when a consumer exists (deliberately deferred).

## Compliance

`validate_manifests` continues to guard the pipeline file; the M2 test suite includes the
golden-replay test (snapshot deleted ⇒ identical state) — CI fails if the log stops being
the source of truth. OQ-11 and OQ-17 are closed.
