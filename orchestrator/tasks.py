"""Task engine v1 — the Workflow Engine's 13-state lifecycle as pure functions
(SPEC-0004). No IO here: the reducer folds task events into task state; command
helpers validate and produce the events the CLI appends.

v1 boundary: no fan-out/fan-in, no cross-machine workers, no preemption (growth-plan
triggers). Timers are detection-on-read (ADR-0006).
"""
import datetime

TERMINAL = {"done", "failed", "cancelled"}

# Which task-event kinds may fire from which states (SPEC-0004 FR-3).
ALLOWED_FROM = {
    "briefed":   {"created"},
    "queued":    {"briefed", "blocked"},
    "started":   {"queued", "rework"},
    "delivered": {"running"},
    "verdict":   {"in-review"},
    "approved":  {"awaiting-approval"},
    "denied":    {"awaiting-approval"},
    "failed_cmd": {"running"},
    "parked":    {"queued", "blocked", "running"},
    "resumed":   {"parked"},
    "heartbeat": {"running"},
    "cancelled": None,  # any non-terminal
}

BRIEF_REQUIRED = ("objective", "worker", "artifact")
MAX_TRANSIENT_ATTEMPTS = 3   # 4th failure escalates and blocks (FR-6)
MAX_REWORK_LOOPS = 2         # 3rd failing verdict fails the task (FR-7)


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc)


def parse_ts(ts):
    return datetime.datetime.fromisoformat(ts)


def _fresh(task_id):
    return {"id": task_id, "state": None, "brief": {}, "attempts": 0,
            "rework_count": 0, "last_event": None, "state_since": None,
            "approval_escalated": False, "parked_until": None, "history": []}


def derive_tasks(events):
    """Fold the task stream into {task_id: task}."""
    tasks = {}
    for e in events:
        tid = e["task"]
        t = tasks.setdefault(tid, _fresh(tid))
        kind = e["kind"]
        t["last_event"] = e["timestamp"]
        t["history"].append(kind)
        if kind == "created":
            t["state"] = "created"
            t["brief"].update(e.get("brief", {}))
        elif kind == "briefed":
            t["brief"].update(e.get("brief", {}))
            t["state"] = "briefed"
        elif kind == "queued":
            t["state"] = "queued"
        elif kind == "blocked":
            t["state"] = "blocked"
        elif kind == "started":
            t["state"] = "running"
        elif kind == "delivered":
            t["state"] = "in-review"  # auto-hop delivered -> in-review (engine design §2)
        elif kind == "verdict":
            if e["verdict"] == "pass":
                t["state"] = "awaiting-approval" if t["brief"].get("approval") else "done"
            else:
                t["rework_count"] += 1
                t["state"] = "failed" if t["rework_count"] > MAX_REWORK_LOOPS else "rework"
        elif kind == "approved":
            t["state"] = "done"
        elif kind == "denied":
            t["state"] = "failed"
        elif kind == "failed_cmd":
            if e["failure_type"] == "structural":
                t["state"] = "failed"
            else:
                t["attempts"] += 1
                t["state"] = "queued" if t["attempts"] <= MAX_TRANSIENT_ATTEMPTS else "blocked"
        elif kind == "parked":
            t["state"] = "parked"
            t["parked_until"] = e.get("until")
        elif kind == "resumed":
            t["state"] = "queued"
            t["parked_until"] = None
        elif kind == "cancelled":
            t["state"] = "cancelled"
        elif kind == "escalation":
            if e.get("reason") == "approval-timeout":
                t["approval_escalated"] = True
        if kind in ("created", "briefed", "queued", "blocked", "started", "delivered",
                    "verdict", "approved", "denied", "failed_cmd", "parked", "resumed",
                    "cancelled"):
            t["state_since"] = e["timestamp"]
    return tasks


def check_transition(task, event_kind):
    """None if allowed; otherwise an error message naming the allowed states."""
    allowed = ALLOWED_FROM.get(event_kind)
    state = task["state"] if task else None
    if event_kind == "cancelled":
        if state in TERMINAL:
            return f"task is terminal ({state}); cannot cancel"
        return None
    if allowed is None:
        return None
    if state not in allowed:
        return (f"cannot '{event_kind}' from state '{state}' — "
                f"allowed from: {', '.join(sorted(allowed))}")
    return None


def detect_cycle(tasks, new_id, depends_on):
    """True if adding new_id -> depends_on creates a cycle (SPEC-0004 FR-5)."""
    graph = {tid: t["brief"].get("depends_on", []) for tid, t in tasks.items()}
    graph[new_id] = list(depends_on)
    seen, stack = set(), set()

    def visit(node):
        if node in stack:
            return True
        if node in seen or node not in graph:
            return False
        stack.add(node)
        cyclic = any(visit(dep) for dep in graph[node])
        stack.discard(node)
        seen.add(node)
        return cyclic

    return visit(new_id)


def unmet_dependencies(tasks, task):
    return [dep for dep in task["brief"].get("depends_on", [])
            if tasks.get(dep, {}).get("state") != "done"]


def wip_conflict(tasks, task):
    """The running task blocking this worker, if any (FR-11: WIP = 1 per worker)."""
    worker = task["brief"].get("worker")
    for other in tasks.values():
        if other["id"] != task["id"] and other["state"] == "running" \
                and other["brief"].get("worker") == worker:
            return other["id"]
    return None


def missing_brief_fields(task):
    return [f for f in BRIEF_REQUIRED if not task["brief"].get(f)]


def is_stale(task, now, heartbeat_hours):
    """ADR-0006: running with no event within the heartbeat window."""
    if task["state"] != "running" or not task["last_event"]:
        return False
    age = now - parse_ts(task["last_event"])
    return age > datetime.timedelta(hours=heartbeat_hours)


def on_read_events(tasks, now, actor):
    """Detection-on-read effects (FR-8/FR-9): events the reader must append.

    - parked past its resume date -> resumed (auto)
    - awaiting-approval past its SLA -> one-time escalation (never auto-approve)
    """
    pending = []
    for t in tasks.values():
        if t["state"] == "parked" and t["parked_until"]:
            if now.date() >= datetime.date.fromisoformat(t["parked_until"]):
                pending.append({"kind": "resumed", "task": t["id"], "actor": actor,
                                "cause": f"auto-resume: parked-until {t['parked_until']} reached"})
        elif t["state"] == "awaiting-approval" and not t["approval_escalated"]:
            sla = t["brief"].get("sla_hours")
            if sla and t["state_since"]:
                waited = now - parse_ts(t["state_since"])
                if waited > datetime.timedelta(hours=sla):
                    pending.append({"kind": "escalation", "task": t["id"], "actor": actor,
                                    "reason": "approval-timeout",
                                    "cause": f"awaiting approval > {sla}h SLA — escalating, "
                                             "never auto-approving (engine design §5)"})
    return pending


def schedule_order(tasks):
    """Queued tasks in scheduling order: priority asc, then oldest first (FR-11)."""
    queued = [t for t in tasks.values() if t["state"] == "queued"]
    return sorted(queued, key=lambda t: (t["brief"].get("priority", 100),
                                         t["state_since"] or ""))
