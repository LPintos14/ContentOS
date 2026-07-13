# SPEC-0002: Event-Sourced Orchestrator Core (Milestone M2)

| Field | Value |
|-------|-------|
| **Status** | Approved |
| **Revision** | 1 |
| **Owner** | CTO |
| **Date** | 2026-07-11 |
| **Related** | Roadmap M2 (approved), REV-8, REV-11a, ARF-04/05/09, OQ-11/17, [ADR-0004](../docs/decisions/adr/0004-event-log-storage-and-interface.md) |

> Approval basis: the stakeholder-approved roadmap defines M2's charter; REV-11a (approved
> enterprise review) adds the event-store interface requirement. This SPEC concretizes
> both without expansion.

## 1. Summary

The orchestrator's truth becomes an **append-only event log** behind a published
**event-store interface** (REV-11a). Every state-changing command emits an event with
actor, timestamp, and cause; self-review checks require `--evidence`; current state is
derived by replay; the old snapshot becomes a non-authoritative cache. The existing
local state migrates automatically via a recorded migration event.

## 2. Problem & goals

- **Problem:** checks are self-attested booleans with no actor, time, or evidence
  (ARF-04); state transitions overwrite silently (ARF-05); all logic lives in one module
  (ARF-09).
- **Goals:** G1 every state change is an auditable event; G2 state is replay-derived
  (log wins); G3 evidence required where the gate demands it; G4 storage behind an
  interface so backends can swap (REV-11a); G5 module split.
- **Non-goals:** task-level engine (M4); instance separation (M3); subscribe/notify
  machinery (arrives with the Watchdog, M7).

## 3. Requirements

- **FR-1** `orchestrator/eventstore.py`: an `EventStore` interface (`append`, `replay`)
  and a `JsonlEventStore` implementation. Events gain `event_id` (sequential) and
  `timestamp` (UTC ISO) at append.
- **FR-2** Event shape: `{event_id, timestamp, actor, kind, cause, ...}` with kinds
  `check | uncheck | approve | advance | migration`. Actor from `CONTENTOS_ACTOR` or the
  OS user.
- **FR-3** `orchestrator/gates.py`: gate logic extracted (pure functions).
- **FR-4** `orchestrator/core.py`: pure reducer `apply(state, event)` and
  `derive_state(pipeline, events)` — replay is the only source of current state.
- **FR-5** CLI: `check <id> [--evidence <ref>]`; `--evidence` **required** for
  self-review checks, optional otherwise. `approve`/`advance` emit events;
  `advance` records `from`/`to`.
- **FR-6** Snapshot `.state.json` becomes a derived cache (written after commands,
  never read as truth; log wins).
- **FR-7** Migration: on first run, an existing legacy `.state.json` is imported as a
  single `migration` event (cause recorded); no history invented.
- **FR-8** Event log location per ADR-0004: `logs/events/phase-gates.jsonl`,
  **committed** (resolves FA-08). Path configurable via `events_file` in `pipeline.json`.
- **NFR-1** Zero dependencies; **NFR-2** replay of the current log < 1 s.

## 4. Acceptance criteria

- [ ] AC-1 Every state-changing command appends exactly one event with actor, timestamp,
      kind, and cause (tests).
- [ ] AC-2 **Golden replay:** deleting the snapshot changes nothing — `status` output is
      identical, derived purely from the log (test).
- [ ] AC-3 `check` on a self-review criterion without `--evidence` fails with a clear
      error; with evidence it records the reference (tests).
- [ ] AC-4 A legacy snapshot is imported as a `migration` event exactly once, preserving
      state (test).
- [ ] AC-5 Gate semantics unchanged: all existing M1 tests still pass (updated only for
      the new evidence requirement).
- [ ] AC-6 The real repository's meta-state (instance #0) is migrated and its event log
      committed.

## 5. Rollback & migration

- **Rollback:** revert the PR — the pre-M2 CLI returns; the event log file is additive
  history and remains valid (ignored by the old CLI). No data loss either direction.
- **Migration:** automatic (FR-7); no manual steps. Instructions: run any command once.

## 6. Rollout & metrics

Single PR (`feat/m2-event-core`) → CI green → stakeholder approval → merge. Success
metric: zero state changes without a corresponding event from this point on.
