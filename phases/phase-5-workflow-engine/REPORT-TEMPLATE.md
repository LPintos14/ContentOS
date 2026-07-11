# Workflow Engine Design

> The deliverable of Phase 5. Design only — no code. Copy to
> `artifacts/workflow-engine-design-<YYYY-MM-DD>.md`.

**Project:** `<name>`
**Designer:** Chief Software Architect (CTO)
**Date:** `<YYYY-MM-DD>`
**Base documents:** `<approved worker system, executive, and organization designs>`
**Status:** `Draft | Under Review | Approved`

---

## 1. Executive Summary

The engine in one page: the lifecycle spine, the defining architectural choices
(event sourcing, idempotency, closed human-point list), and what it inherits from the
approved designs.

## 2. Task Lifecycle

The closed state machine: diagram, then a table — state, entry condition, exit
transitions, owning role. Terminal states explicit.

## 3. Delegation

Task creation and assignment rules; the brief contract; authority-with-the-brief.

## 4. Scheduling

Ordering, priorities, WIP limits, SLA timers, preemption.

## 5. Approvals

Approval-gated transitions; the routing rules; recording; timeout behavior.
**Decision tree required.**

## 6. Retries

Per failure type: initiator, limits, backoff, retry-state location, idempotency safeguards.
**Decision tree required (failure handling).**

## 7. Recovery

Event-log replay; parked-task resumption; orphan detection; manual last resort.

## 8. Parallel Execution

Default concurrency; single-writer rule; conflict prevention by construction.

## 9. Dependencies

Declaration, DAG discipline, blocking vs. warning, failure propagation.

## 10. Event Handling

Event taxonomy; append-only record shape (actor, timestamp, cause); subscribers;
delivery guarantees.

## 11. Monitoring

Event-derived metrics; watchers per metric; alert thresholds; Watchdog wiring.

## 12. Human Intervention Points

The closed list: transition · human role · justification · SLA. Anything absent is
autonomous by design. **Escalation decision tree required.**

## 13. Revisions and Consistency

Divergences from approved designs as named revisions (`REV-N`, continuing the numbering
of record); confirmation that the Worker Contract, decision rights, and failure typing
are honored.

## 14. Open Questions

What this design could not settle, and which decision (ADR/CDR) or phase settles it.

---

### Sign-off
- **Designer:** Chief Software Architect (CTO) · `<date>`
- **Approved by:** `<stakeholder>` · `<date>`

> On approval, this design becomes the specification base for the engine's
> implementation SPECs in the Implement rung (with ARF-03/04/05/07 as the first tickets).
