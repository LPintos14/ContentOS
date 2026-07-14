# SPEC-0007: Monitoring & Watchdog v1 (Milestone M7)

| Field | Value |
|-------|-------|
| **Status** | Approved |
| **Revision** | 1 |
| **Owner** | CTO |
| **Date** | 2026-07-14 |
| **Related** | Roadmap M7 (approved), [Workflow Engine Design](../artifacts/workflow-engine-design-2026-07-11.md) §11, ADR-0006 (detection-on-read), ADR-0007, OQ-18 |

> Approval basis: the stakeholder-approved roadmap defines M7's charter; the engine
> design's §11 monitoring table defines the thresholds this SPEC mechanizes.

## 1. Summary

The Watchdog role becomes a tool: `scripts/watchdog.py` **scans** an instance's event
streams and applies the engine's thresholds (stalls, staleness, approval SLA breaches,
gate-pending), raising **deduplicated alerts** through a configurable channel command
and recording them on an alerts stream; unacked critical alerts **escalate after 1 h**;
and a **digest** generator produces the COO's weekly artifact from events — including
the evidence-audit sample promised in M2.

## 2. Requirements

- **FR-1** `watchdog.py scan`: reads phase + task streams of the selected instance
  (`CONTENTOS_PROJECT_ROOT`); conditions v1 — `task-stall` (queued/blocked >
  `stall_days`, default 3), `task-stale` (running past `heartbeat_hours`, ADR-0006),
  `approval-overdue` (from the engine's timeout escalations; **critical**),
  `phase-approval-pending` (gate PASSES but unapproved > `stall_days`).
- **FR-2** Alert channel abstraction: `CONTENTOS_ALERT_CMD` receives the alert
  (title + body on stdin); unset → alerts print to stdout, visibly. The documented
  production channel is `gh issue create` (GitHub issue + mobile notification via the
  GitHub app — the OQ-18 candidate channel).
- **FR-3** Alerts are events (`logs/events/alerts.jsonl`): raised once per condition
  (deduplicated against un-acked alerts); `watchdog.py ack <alert-id>` records
  acknowledgment.
- **FR-4** Escalation: a **critical** alert unacked after `escalate_hours` (default 1)
  raises a one-time escalated alert on the next scan.
- **FR-5** `watchdog.py digest`: markdown digest to `artifacts/digests/` — phase
  status, task counts by state, cycle time (briefed→done), rework rate, retry rate,
  **approval latency** (the CEO's KPI), escalations by reason, alert summary,
  knowledge-register activity, and an **evidence-audit sample** (up to 3 evidence-carrying
  check events for QM review). Non-critical findings live here, not as alerts
  (the severity budget against alert fatigue).
- **FR-6** OQ-18 (channel sufficiency) is an **operational** acceptance: one month of
  use reviewed at M8; this SPEC delivers the channel and the runbook documenting the test.
- **NFR-1** Zero dependencies; the Watchdog is a **reader** plus its own alert stream —
  it never mutates phase or task streams.

## 3. Acceptance criteria

- [ ] AC-1 A fixture stall raises exactly one alert through the channel command, with
      an alert event recorded (test).
- [ ] AC-2 A critical alert unacked past `escalate_hours` escalates exactly once on the
      next scan; an acked one does not (tests, seeded clocks).
- [ ] AC-3 The digest generates **from real events** (instance #0's committed streams)
      with the required metric sections (test + live run).
- [ ] AC-4 Re-scan does not duplicate active alerts (test).
- [ ] AC-5 Prior suite green; battery clean.
- [ ] *(operational)* OQ-18: one month of channel use reviewed at M8; CDR if it fails.

## 4. Rollback & migration

- **Rollback:** revert the PR — the Watchdog is a reader; disabling it loses visibility,
  never data. The alerts stream remains valid history.
- **Migration:** none.

## 5. Rollout & metrics

Single PR → CI green → stakeholder approval → merge. Success metric: zero incidents
discovered by the human before the Watchdog (the role's own KPI).
