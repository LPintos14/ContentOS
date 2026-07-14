#!/usr/bin/env python3
"""watchdog: nothing fails silently (SPEC-0007, milestone M7).

Reads the selected instance's event streams (CONTENTOS_PROJECT_ROOT, like the CLI),
applies the engine's thresholds, raises deduplicated alerts through the configurable
channel, and generates the weekly digest.

Usage:
    python3 scripts/watchdog.py scan            Apply thresholds; raise/escalate alerts.
    python3 scripts/watchdog.py ack <alert-id>  Acknowledge an alert.
    python3 scripts/watchdog.py digest          Generate the digest artifact.

Configuration:
    CONTENTOS_PROJECT_ROOT  Instance to watch (default: the framework repo).
    CONTENTOS_ALERT_CMD     Command receiving 'title\\n\\nbody' on stdin per alert.
                            Unset -> alerts print to stdout (visible, side-effect free).
                            Production: see docs/guides/monitoring-runbook.md (gh issue).
    pipeline.json           stall_days (3), heartbeat_hours (24), escalate_hours (1).

The Watchdog is a reader plus its own alerts stream (logs/events/alerts.jsonl); it
never mutates phase or task streams.
"""
import datetime
import json
import os
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
REPO = SCRIPTS.parent
sys.path.insert(0, str(REPO / "orchestrator"))
import core                                # noqa: E402
import gates                               # noqa: E402
import tasks as taskmod                    # noqa: E402
from eventstore import JsonlEventStore     # noqa: E402


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc)


def instance_root():
    # Mirrors the CLI's resolution (contentos.instance_root, ADR-0012):
    # env var, then nearest contentos.json above cwd, then the framework repo.
    env = os.environ.get("CONTENTOS_PROJECT_ROOT")
    if env:
        return Path(env).resolve()
    cwd = Path.cwd().resolve()
    for candidate in (cwd, *cwd.parents):
        if (candidate / "contentos.json").exists():
            return candidate
    return REPO


def load_pipeline():
    return json.loads((REPO / "orchestrator" / "pipeline.json").read_text())


def stream(pipeline, key, default):
    return JsonlEventStore(instance_root() / pipeline.get(key, default))


def business_days_old(ts, now):
    then = datetime.datetime.fromisoformat(ts)
    days, cursor = 0, then
    while cursor.date() < now.date():
        cursor += datetime.timedelta(days=1)
        if cursor.weekday() < 5:
            days += 1
    return days


def active_alerts(alert_events):
    """alert_id -> latest alert event, excluding acked ones."""
    active, acked = {}, set()
    for e in alert_events:
        if e["kind"] == "alert":
            active[e["alert_id"]] = e
        elif e["kind"] == "ack":
            acked.add(e["alert_id"])
    return {aid: e for aid, e in active.items() if aid not in acked}


def detect_conditions(pipeline, now):
    """The engine §11 thresholds -> list of (alert_id, severity, title, body)."""
    conditions = []
    stall_days = pipeline.get("stall_days", 3)
    heartbeat_hours = pipeline.get("heartbeat_hours", 24)

    task_events = list(stream(pipeline, "tasks_file", "logs/events/tasks.jsonl").replay())
    tasks = taskmod.derive_tasks(task_events)
    for t in tasks.values():
        if t["state"] in ("queued", "blocked") and t["state_since"] \
                and business_days_old(t["state_since"], now) > stall_days:
            conditions.append((f"task-stall:{t['id']}", "warning",
                               f"Task stalled: {t['id']}",
                               f"State '{t['state']}' since {t['state_since']} "
                               f"(> {stall_days} business days)."))
        if taskmod.is_stale(t, now, heartbeat_hours):
            conditions.append((f"task-stale:{t['id']}", "warning",
                               f"Task stale: {t['id']}",
                               f"Running with no event for > {heartbeat_hours}h "
                               "(ADR-0006). Heartbeat, re-queue, park, or fail it."))
    for e in task_events:
        if e["kind"] == "escalation" and e.get("reason") == "approval-timeout":
            conditions.append((f"approval-overdue:{e['task']}", "critical",
                               f"Approval overdue: {e['task']}",
                               "Awaiting approval past its SLA — escalated by the "
                               "engine; never auto-approved."))

    phase_store = stream(pipeline, "events_file", "logs/events/phase-gates.jsonl")
    state = core.derive_state(pipeline, phase_store.replay())
    entry = next((p for p in pipeline["phases"] if p["id"] == state["current"]), None)
    if entry:
        manifest = json.loads((REPO / "orchestrator" / entry["path"] / entry["manifest"]).read_text())
        ps = state["phases"].get(entry["id"], {"checked": [], "approved": False})
        criteria_done = {c["id"] for c in gates.required_criteria(pipeline, manifest)} <= set(ps["checked"])
        if criteria_done and not ps["approved"]:
            last = max((e["timestamp"] for e in phase_store.replay()), default=None)
            if last and business_days_old(last, now) > pipeline.get("stall_days", 3):
                conditions.append((f"phase-approval-pending:{entry['id']}", "warning",
                                   f"Phase gate waiting on approval: {entry['id']}",
                                   f"All criteria satisfied; no approval since {last}."))
    return conditions


def send_alert(title, body):
    cmd = os.environ.get("CONTENTOS_ALERT_CMD")
    payload = f"{title}\n\n{body}"
    if not cmd:
        print(f"[watchdog] ALERT (stdout — no CONTENTOS_ALERT_CMD): {title}\n  {body}")
        return
    subprocess.run(cmd, input=payload, text=True, shell=True, timeout=120)
    print(f"[watchdog] ALERT sent via channel: {title}")


def cmd_scan(pipeline):
    now = now_utc()
    alerts = stream(pipeline, "alerts_file", "logs/events/alerts.jsonl")
    alert_events = list(alerts.replay())
    active = active_alerts(alert_events)
    raised = 0

    for alert_id, severity, title, body in detect_conditions(pipeline, now):
        if alert_id in active:
            continue  # deduplicated: already raised and unacked
        alerts.append({"kind": "alert", "alert_id": alert_id, "severity": severity,
                       "actor": "watchdog", "title": title, "cause": body})
        send_alert(f"[{severity}] {title}", body)
        raised += 1

    escalate_hours = pipeline.get("escalate_hours", 1)
    for alert_id, event in list(active.items()):
        if event["severity"] != "critical" or alert_id.endswith("/escalated"):
            continue
        escalated_id = alert_id + "/escalated"
        if escalated_id in active:
            continue
        age = now - datetime.datetime.fromisoformat(event["timestamp"])
        if age > datetime.timedelta(hours=escalate_hours):
            alerts.append({"kind": "alert", "alert_id": escalated_id,
                           "severity": "critical", "actor": "watchdog",
                           "title": f"ESCALATED unacked: {event['title']}",
                           "cause": f"Critical alert unacked > {escalate_hours}h — "
                                    "next hop up the chain (engine design §12)."})
            send_alert(f"[critical] ESCALATED: {event['title']}",
                       f"Unacked for > {escalate_hours}h.")
            raised += 1

    print(f"[watchdog] scan complete: {raised} alert(s) raised, "
          f"{len(active)} previously active.")
    return 0


def cmd_ack(pipeline, alert_id):
    alerts = stream(pipeline, "alerts_file", "logs/events/alerts.jsonl")
    known = {e["alert_id"] for e in alerts.replay() if e["kind"] == "alert"}
    if alert_id not in known:
        sys.exit(f"Unknown alert '{alert_id}'. Known: {', '.join(sorted(known)) or '(none)'}")
    alerts.append({"kind": "ack", "alert_id": alert_id,
                   "actor": os.environ.get("CONTENTOS_ACTOR", "operator"),
                   "cause": "acknowledged via watchdog CLI"})
    print(f"[watchdog] acked: {alert_id}")
    return 0


def _durations_hours(pairs):
    if not pairs:
        return None
    total = sum((b - a).total_seconds() for a, b in pairs)
    return total / len(pairs) / 3600


def cmd_digest(pipeline):
    now = now_utc()
    root = instance_root()
    task_events = list(stream(pipeline, "tasks_file", "logs/events/tasks.jsonl").replay())
    tasks = taskmod.derive_tasks(task_events)
    phase_events = list(stream(pipeline, "events_file", "logs/events/phase-gates.jsonl").replay())
    alert_events = list(stream(pipeline, "alerts_file", "logs/events/alerts.jsonl").replay())
    state = core.derive_state(pipeline, iter(phase_events))

    ts = {}
    for e in task_events:
        ts.setdefault(e["task"], {}).setdefault(e["kind"], []).append(e["timestamp"])
    cycle_pairs, approval_pairs = [], []
    for tid, kinds in ts.items():
        if "briefed" in kinds and tasks.get(tid, {}).get("state") == "done":
            end = (kinds.get("approved") or kinds.get("verdict"))[-1]
            cycle_pairs.append((datetime.datetime.fromisoformat(kinds["briefed"][0]),
                                datetime.datetime.fromisoformat(end)))
        if "approved" in kinds and "verdict" in kinds:
            approval_pairs.append((datetime.datetime.fromisoformat(kinds["verdict"][-1]),
                                   datetime.datetime.fromisoformat(kinds["approved"][-1])))
    verdicts = [e for e in task_events if e["kind"] == "verdict"]
    rework_rate = (sum(1 for e in verdicts if e["verdict"] == "fail") / len(verdicts)
                   if verdicts else None)
    starts = [e for e in task_events if e["kind"] == "started"]
    retries = [e for e in task_events if e["kind"] == "retry"]
    escalations = {}
    for e in task_events:
        if e["kind"] == "escalation":
            escalations[e.get("reason", "?")] = escalations.get(e.get("reason", "?"), 0) + 1
    by_state = {}
    for t in tasks.values():
        by_state[t["state"]] = by_state.get(t["state"], 0) + 1
    evidence_sample = [e for e in phase_events
                       if e["kind"] == "check" and e.get("evidence")][-3:]
    learnings_dir = REPO / "artifacts" / "learnings"
    learnings = sorted(learnings_dir.glob("LRN-*.md")) if learnings_dir.exists() else []
    active = active_alerts(alert_events)

    def fmt_hours(value):
        return f"{value:.1f} h" if value is not None else "n/a (no completed samples)"

    lines = [
        f"# Digest — {root.name} — {now.date().isoformat()}",
        "",
        f"Generated by the Watchdog (SPEC-0007) at {now.isoformat()}.",
        "",
        "## Phase pipeline",
        f"- Current phase: **{state['current']}**",
        "",
        "## Task metrics",
        f"- Tasks by state: {json.dumps(by_state) if by_state else 'none yet'}",
        f"- Cycle time (briefed→done, avg): {fmt_hours(_durations_hours(cycle_pairs))}",
        f"- Approval latency (verdict→approved, avg): {fmt_hours(_durations_hours(approval_pairs))}",
        f"- Rework rate: {f'{rework_rate:.0%}' if rework_rate is not None else 'n/a'}"
        f" | Retry rate: {f'{len(retries)}/{len(starts)} starts' if starts else 'n/a'}",
        f"- Escalations by reason: {json.dumps(escalations) if escalations else 'none'}",
        "",
        "## Alerts",
        f"- Active (unacked): {len(active)}"
        + (f" — {', '.join(sorted(active))}" if active else ""),
        f"- Total raised to date: {sum(1 for e in alert_events if e['kind'] == 'alert')}",
        "",
        "## Knowledge register",
        f"- Learnings: {len(learnings)}"
        + (f" (newest: {learnings[-1].name})" if learnings else ""),
        "",
        "## Evidence-audit sample (QM review — ARF-04 follow-up)",
    ]
    if evidence_sample:
        for e in evidence_sample:
            lines.append(f"- `{e['criterion']}` by {e['actor']} @ {e['timestamp']}: "
                         f"evidence `{e['evidence']}`")
    else:
        lines.append("- no evidence-carrying checks this period")
    lines += ["", "> Severity budget: non-critical findings live in this digest, "
                  "not as alerts (SPEC-0007 FR-5)."]

    out_dir = root / "artifacts" / "digests"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"digest-{now.date().isoformat()}.md"
    out.write_text("\n".join(lines) + "\n")
    print(f"[watchdog] digest written: {out}")
    return 0


def main():
    pipeline = load_pipeline()
    args = sys.argv[1:]
    cmd = args[0] if args else "scan"
    if cmd == "scan":
        sys.exit(cmd_scan(pipeline))
    elif cmd == "ack" and len(args) == 2:
        sys.exit(cmd_ack(pipeline, args[1]))
    elif cmd == "digest":
        sys.exit(cmd_digest(pipeline))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
