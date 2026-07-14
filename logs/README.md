# logs

**Purpose:** the append-only event streams that are the orchestrator's system of record
(REV-8, [ADR-0004](../docs/decisions/adr/0004-event-log-storage-and-interface.md)).

## Contents

| Stream | File | Written by |
|--------|------|-----------|
| Phase-gate events | `events/phase-gates.jsonl` | `orchestrator/contentos.py` via the `EventStore` interface |
| Task events | `events/tasks.jsonl` | The task engine (`task` subcommands, SPEC-0004) |

Archives compact to `archives/` quarterly per the long-term-memory design.

## Conventions

- **Append-only.** Events are never edited or deleted; corrections are new events
  (`correction` kind, CEO-authorized — engine design §7).
- Every event carries `event_id`, `timestamp` (UTC), `actor`, `kind`, `cause`.
- These files are **committed**: history belongs in git (ADR-0004 rationale; resolves
  FA-08). The snapshot cache (`orchestrator/.state.json`) stays gitignored — the log wins.
