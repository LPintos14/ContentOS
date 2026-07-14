# Monitoring Runbook

> Operating the Watchdog (SPEC-0007 / M7): cadence, the alert channel, acks and
> escalations, and the OQ-18 channel review.

## Cadence

Until scheduling exists, the Watchdog runs with the operator's session:

```bash
python3 scripts/watchdog.py scan     # start of every working session (daily)
python3 scripts/watchdog.py digest   # weekly (the COO's artifact)
```

`scan` applies the engine's thresholds (detection-on-read, ADR-0006): task stalls
(> `stall_days` business days queued/blocked), stale running tasks
(> `heartbeat_hours`), approval-overdue escalations (critical), and phase gates
waiting on approval. Thresholds live in `orchestrator/pipeline.json`.

## The alert channel (OQ-18)

Alerts go through `CONTENTOS_ALERT_CMD` — any command receiving `title\n\nbody` on
stdin. Production setup (the OQ-18 candidate: GitHub issue + mobile push via the
GitHub app):

```bash
export CONTENTOS_ALERT_CMD='xargs -0 -I{} gh issue create --repo LPintos14/ContentOS --title "$(head -1 <<<{})" --body "{}" 2>/dev/null || gh issue create --repo LPintos14/ContentOS --title "Watchdog alert" --body-file -'
```

Simpler, equally valid: `export CONTENTOS_ALERT_CMD='gh issue create --repo LPintos14/ContentOS --title "Watchdog alert" --body-file -'`

Unset, alerts print to stdout — visible, never silent, no side effects (the CI-safe
default).

**The OQ-18 review:** after one month of operation, answer — did every critical alert
reach you within its SLA? Any missed? If the channel failed, a CDR selects the second
channel. Review lands with M8's closeout.

## Acks and escalation

- Acknowledge: `python3 scripts/watchdog.py ack <alert-id>` (records actor + timestamp).
- A **critical** alert unacked past `escalate_hours` (default 1) escalates **once** on
  the next scan — the chain's next hop per the engine design §12.
- Alerts and acks are events (`logs/events/alerts.jsonl`) — auditable like everything.

## The digest

Weekly, to `artifacts/digests/` in the instance: phase status, task metrics (cycle
time, **approval latency** — the CEO's own KPI), rework/retry rates, escalations by
reason, alert summary, knowledge-register activity, and the **evidence-audit sample**
(3 evidence-carrying checks for the Quality Manager to spot-check — the ARF-04
follow-up). Non-critical findings belong here, not in alerts — the severity budget
against alert fatigue.
