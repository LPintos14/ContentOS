#!/usr/bin/env python3
"""ContentOS orchestrator — event-sourced gate keeper for the phase pipeline.

Every state-changing command appends an event (actor, timestamp, cause, evidence) to
the append-only log; current state is derived by replay (the log wins — the snapshot
file is a non-authoritative cache). See ADR-0004 and SPEC-0002.

One framework serves many project instances (SPEC-0003, REV-10): an instance holds its
own contentos.json, event log, artifacts, and cache; `CONTENTOS_PROJECT_ROOT` selects
which instance a command operates on. The framework repo itself is instance #0.

Zero dependencies — standard library only. Runs on any Python 3.

Usage:
    python contentos.py status                         Show the current phase and gate.
    python contentos.py check <id> [--evidence <ref>]  Mark a criterion satisfied.
                                                       Evidence REQUIRED for self-review
                                                       checks (sr-*), optional otherwise.
    python contentos.py uncheck <id>                   Un-mark a criterion.
    python contentos.py approve                        Record stakeholder approval.
    python contentos.py advance                        Move to the next phase (gate must pass).
    python contentos.py init <path> [--project <name>] Create a new project instance.
    python contentos.py task <sub> ...                 Task engine (SPEC-0004): create,
                                                       brief, queue, start, deliver,
                                                       verdict, approve, deny, fail,
                                                       park, resume, cancel, heartbeat,
                                                       list, next, show.

Configuration:
    CONTENTOS_PROJECT_ROOT  The instance to operate on (default: the framework repo —
                            instance #0).
    CONTENTOS_ACTOR         Actor recorded on events (default: OS user). Target format
                            per ER-04: org/project/role/instance.
    Event log path:         pipeline.json -> "events_file" (relative to instance root).
"""
import datetime
import getpass
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core     # noqa: E402
import gates    # noqa: E402
import tasks as taskmod  # noqa: E402
from eventstore import JsonlEventStore  # noqa: E402

ROOT = Path(__file__).resolve().parent
PIPELINE = ROOT / "pipeline.json"


def load_pipeline():
    return json.loads(PIPELINE.read_text())


def actor():
    return os.environ.get("CONTENTOS_ACTOR") or getpass.getuser()


def instance_root():
    """The project instance this command operates on (SPEC-0003 FR-2; ADR-0012).

    Resolution order: CONTENTOS_PROJECT_ROOT env var; else the nearest ancestor of
    the working directory containing contentos.json (plug-and-play: `cd my-project
    && contentos status`); else the framework repo (instance #0).
    """
    env = os.environ.get("CONTENTOS_PROJECT_ROOT")
    if env:
        return Path(env).resolve()
    cwd = Path.cwd().resolve()
    for candidate in (cwd, *cwd.parents):
        if (candidate / "contentos.json").exists():
            return candidate
    return ROOT.parent  # instance #0: the framework repo itself


def framework_version():
    """The running framework's commit (best effort; git is the platform tool)."""
    try:
        out = subprocess.run(["git", "-C", str(ROOT.parent), "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True)
        if out.returncode == 0:
            return out.stdout.strip()
    except OSError:
        pass
    return "unknown"


def instance_manifest(root):
    path = root / "contentos.json"
    if path.exists():
        return json.loads(path.read_text())
    return None


def open_store(pipeline):
    rel = pipeline.get("events_file", "logs/events/phase-gates.jsonl")
    return JsonlEventStore((instance_root() / rel).resolve())


def migrate_if_needed(store, pipeline):
    """Import a legacy snapshot as a single migration event (SPEC-0002 FR-7).

    Legacy candidates are strictly instance-local: the instance's own cache, plus —
    for instance #0 only — the pre-M3 orchestrator-dir cache. Never another
    instance's state (isolation, SPEC-0003 AC-2).
    """
    if store.exists():
        return
    cache_name = pipeline.get("state_file", ".state.json")
    candidates = [instance_root() / cache_name]
    if instance_root() == ROOT.parent:  # instance #0: honor the pre-M3 location
        candidates.append(ROOT / cache_name)
    for legacy in candidates:
        if legacy.exists():
            snapshot = json.loads(legacy.read_text())
            store.append({
                "kind": "migration", "actor": actor(),
                "cause": "import of legacy snapshot .state.json (pre-event-log state)",
                "state": snapshot,
            })
            return


def current_state(store, pipeline):
    return core.derive_state(pipeline, store.replay())


def write_cache(pipeline, state):
    """Non-authoritative snapshot for human inspection. Never read as truth."""
    cache = instance_root() / pipeline.get("state_file", ".state.json")
    cache.write_text(json.dumps(state, indent=2) + "\n")


def current_entry(pipeline, state):
    for entry in pipeline["phases"]:
        if entry["id"] == state["current"]:
            return entry
    sys.exit(f"Unknown phase in state: {state['current']}")


def load_manifest(entry):
    return json.loads((ROOT / entry["path"] / entry["manifest"]).read_text())


def phase_state(state, phase_id):
    return state["phases"].get(phase_id, {"checked": [], "approved": False})


def cmd_status(pipeline, store):
    state = current_state(store, pipeline)
    entry = current_entry(pipeline, state)
    manifest = load_manifest(entry)
    ps = phase_state(state, entry["id"])
    inst = instance_manifest(instance_root())
    if inst:
        pin, running = inst.get("framework_pin", "?"), framework_version()
        line = f"Project: {inst.get('project', instance_root().name)} (framework pin: {pin})"
        if pin not in ("self", running):
            line += (f"\nWARNING: instance pins framework {pin} but {running} is running — "
                     "review and bump the pin in contentos.json (ADR-0005)")
        print(f"\n{line}", end="")
    print(f"\nContentOS — current phase: {manifest['name']} "
          f"(Phase {manifest['number']}, rung: {manifest['rung']})\n")
    print("Exit criteria:")
    for c in manifest.get("exit_criteria", []):
        mark = "x" if c["id"] in ps["checked"] else " "
        print(f"  [{mark}] {c['id']}: {c['text']}")
    review = gates.review_checks(pipeline, manifest)
    if review:
        print("\nSelf-Review gate (prompts/self-review.md):")
        for c in review:
            mark = "x" if c["id"] in ps["checked"] else " "
            print(f"  [{mark}] {c['id']}: {c['text']}")
    gate = manifest.get("gate", {})
    if gate.get("requires_approval"):
        mark = "x" if ps["approved"] else " "
        print(f"\n  [{mark}] approval by {gate.get('approver', 'stakeholder')}")
    verdict = "PASSES — ready to advance" if gates.gate_passes(pipeline, manifest, ps) else "BLOCKED"
    print(f"\nGate: {verdict}\n")


def cmd_check(pipeline, store, criterion, evidence, value=True):
    state = current_state(store, pipeline)
    entry = current_entry(pipeline, state)
    manifest = load_manifest(entry)
    valid = {c["id"] for c in gates.required_criteria(pipeline, manifest)}
    if criterion not in valid:
        sys.exit(f"Unknown criterion '{criterion}'. Valid: {', '.join(sorted(valid))}")
    if value and criterion in gates.review_check_ids(pipeline, manifest) and not evidence:
        sys.exit(f"Self-review check '{criterion}' requires --evidence <ref> "
                 "(a path, URL, or record that satisfies it). See ARF-04.")
    event = {
        "kind": "check" if value else "uncheck", "actor": actor(),
        "phase": entry["id"], "criterion": criterion,
        "cause": f"criterion {'satisfied' if value else 'withdrawn'} via CLI",
    }
    if evidence:
        event["evidence"] = evidence
    store.append(event)
    write_cache(pipeline, current_state(store, pipeline))
    print(f"{'Checked' if value else 'Unchecked'}: {criterion}"
          + (f" (evidence: {evidence})" if evidence else ""))


def cmd_approve(pipeline, store):
    state = current_state(store, pipeline)
    entry = current_entry(pipeline, state)
    store.append({
        "kind": "approve", "actor": actor(), "phase": entry["id"],
        "cause": "stakeholder approval recorded via CLI",
    })
    write_cache(pipeline, current_state(store, pipeline))
    print(f"Approval recorded for phase '{entry['id']}'.")


def cmd_advance(pipeline, store):
    state = current_state(store, pipeline)
    entry = current_entry(pipeline, state)
    manifest = load_manifest(entry)
    ps = phase_state(state, entry["id"])
    if not gates.gate_passes(pipeline, manifest, ps):
        sys.exit("Gate BLOCKED — cannot advance. Run 'status' to see what's missing.")
    idx = next(i for i, e in enumerate(pipeline["phases"]) if e["id"] == entry["id"])
    if idx + 1 >= len(pipeline["phases"]):
        print("This is the last registered phase. Nothing to advance to yet.")
        return
    nxt = pipeline["phases"][idx + 1]["id"]
    store.append({
        "kind": "advance", "actor": actor(),
        "from": entry["id"], "to": nxt,
        "cause": "gate passed: all criteria, self-review, and approval satisfied",
    })
    write_cache(pipeline, current_state(store, pipeline))
    print(f"Advanced: {entry['id']} -> {nxt}")


def open_task_store(pipeline):
    rel = pipeline.get("tasks_file", "logs/events/tasks.jsonl")
    return JsonlEventStore((instance_root() / rel).resolve())


def load_tasks(store, pipeline):
    """Derive tasks, apply detection-on-read effects (auto-resume, SLA escalations)."""
    tasks = taskmod.derive_tasks(store.replay())
    pending = taskmod.on_read_events(tasks, taskmod.now_utc(), actor())
    for event in pending:
        store.append(event)
        print(f"[engine] {event['kind']}: {event['task']} — {event['cause']}")
    if pending:
        tasks = taskmod.derive_tasks(store.replay())
    return tasks


def _flags(args):
    """['--a','1','pos','--b','2'] -> ('pos', {'a':'1','b':'2'}); flags may repeat pos."""
    positional, flags, rest = None, {}, list(args)
    while rest:
        token = rest.pop(0)
        if token.startswith("--"):
            if not rest:
                sys.exit(f"flag {token} needs a value")
            flags[token[2:]] = rest.pop(0)
        elif positional is None:
            positional = token
        else:
            sys.exit(f"unexpected argument: {token}")
    return positional, flags


def _append_task_event(store, pipeline, event):
    store.append(event)


def _require(tasks, task_id):
    if task_id not in tasks:
        sys.exit(f"Unknown task '{task_id}'. Existing: {', '.join(sorted(tasks)) or '(none)'}")
    return tasks[task_id]


def _guard(task, kind):
    error = taskmod.check_transition(task, kind)
    if error:
        sys.exit(f"{task['id']}: {error}")


def cmd_task(pipeline, args):
    store = open_task_store(pipeline)
    sub = args[0] if args else "list"
    rest = args[1:]
    tasks = load_tasks(store, pipeline)
    heartbeat_hours = pipeline.get("heartbeat_hours", 24)

    if sub == "create":
        tid, f = _flags(rest)
        if not tid or not f.get("objective"):
            sys.exit("usage: task create <id> --objective <text> [--priority N] [--depends-on a,b]")
        if tid in tasks:
            sys.exit(f"Task '{tid}' already exists.")
        deps = [d for d in f.get("depends-on", "").split(",") if d]
        if taskmod.detect_cycle(tasks, tid, deps):
            sys.exit(f"Refused: depends-on {deps} creates a dependency cycle (engine design §9).")
        brief = {"objective": f["objective"], "depends_on": deps,
                 "priority": int(f.get("priority", 100))}
        store.append({"kind": "created", "task": tid, "actor": actor(), "brief": brief,
                      "cause": "task registered"})
        print(f"Created: {tid}")

    elif sub == "brief":
        tid, f = _flags(rest)
        task = _require(tasks, tid)
        _guard(task, "briefed")
        brief = {}
        for key in ("worker", "artifact", "inputs", "sla-hours", "approval"):
            if key in f:
                brief[key.replace("-", "_")] = f[key]
        if "sla_hours" in brief:
            brief["sla_hours"] = float(brief["sla_hours"])
        if "approval" in brief:
            brief["approval"] = brief["approval"].lower() in ("true", "yes", "1")
        merged = dict(task["brief"], **brief)
        missing = [k for k in taskmod.BRIEF_REQUIRED if not merged.get(k)]
        if missing:
            sys.exit(f"Brief incomplete — missing: {', '.join(missing)} "
                     "(the execution contract requires them; ARF-07).")
        store.append({"kind": "briefed", "task": tid, "actor": actor(), "brief": brief,
                      "cause": "brief completed: execution contract satisfied"})
        print(f"Briefed: {tid} (worker: {merged['worker']})")

    elif sub == "queue":
        tid, _ = _flags(rest)
        task = _require(tasks, tid)
        _guard(task, "queued")
        unmet = taskmod.unmet_dependencies(tasks, task)
        if unmet:
            store.append({"kind": "blocked", "task": tid, "actor": actor(),
                          "cause": f"hard dependencies not done: {', '.join(unmet)}"})
            print(f"Blocked: {tid} (waiting on {', '.join(unmet)})")
        else:
            store.append({"kind": "queued", "task": tid, "actor": actor(),
                          "cause": "dependencies satisfied"})
            print(f"Queued: {tid}")

    elif sub == "start":
        tid, _ = _flags(rest)
        task = _require(tasks, tid)
        _guard(task, "started")
        conflict = taskmod.wip_conflict(tasks, task)
        if conflict:
            sys.exit(f"WIP limit: worker '{task['brief'].get('worker')}' is already "
                     f"running '{conflict}' (one engagement per worker — Worker Contract).")
        store.append({"kind": "started", "task": tid, "actor": actor(),
                      "cause": "engagement started"})
        print(f"Running: {tid}")

    elif sub == "deliver":
        tid, f = _flags(rest)
        task = _require(tasks, tid)
        _guard(task, "delivered")
        if not f.get("artifact"):
            sys.exit("usage: task deliver <id> --artifact <ref>")
        store.append({"kind": "delivered", "task": tid, "actor": actor(),
                      "artifact": f["artifact"],
                      "cause": "artifact delivered; auto-hop to in-review"})
        print(f"In review: {tid} (artifact: {f['artifact']})")

    elif sub == "verdict":
        tid, f = _flags(rest)
        task = _require(tasks, tid)
        _guard(task, "verdict")
        result = f.get("result")
        if result not in ("pass", "fail"):
            sys.exit("usage: task verdict <id> --result pass|fail [--findings <ref>]")
        event = {"kind": "verdict", "task": tid, "actor": actor(), "verdict": result,
                 "cause": "review verdict rendered"}
        if f.get("findings"):
            event["findings"] = f["findings"]
        store.append(event)
        refreshed = taskmod.derive_tasks(store.replay())[tid]
        if refreshed["state"] == "failed":
            store.append({"kind": "escalation", "task": tid, "actor": actor(),
                          "reason": "rework-exhausted",
                          "cause": f"{taskmod.MAX_REWORK_LOOPS} rework loops used — "
                                   "Quality Manager arbitration required"})
            print(f"Failed: {tid} (rework loops exhausted — escalated)")
        else:
            print(f"Verdict {result}: {tid} -> {refreshed['state']}")

    elif sub in ("approve", "deny"):
        tid, f = _flags(rest)
        task = _require(tasks, tid)
        _guard(task, "approved" if sub == "approve" else "denied")
        kind = "approved" if sub == "approve" else "denied"
        event = {"kind": kind, "task": tid, "actor": actor(),
                 "cause": f.get("reason", f"{kind} by stakeholder via CLI (ADR-0007)")}
        store.append(event)
        print(f"{kind.capitalize()}: {tid}")

    elif sub == "fail":
        tid, f = _flags(rest)
        task = _require(tasks, tid)
        _guard(task, "failed_cmd")
        ftype = f.get("type")
        if ftype not in ("transient", "structural"):
            sys.exit("usage: task fail <id> --type transient|structural --reason <text>")
        store.append({"kind": "failed_cmd", "task": tid, "actor": actor(),
                      "failure_type": ftype,
                      "cause": f.get("reason", "failure reported")})
        refreshed = taskmod.derive_tasks(store.replay())[tid]
        if ftype == "structural":
            store.append({"kind": "escalation", "task": tid, "actor": actor(),
                          "reason": "structural",
                          "cause": "structural failure — no retry; diagnosis to the owner "
                                   f"of the broken thing: {f.get('reason', 'unspecified')}"})
            print(f"Failed (structural): {tid} — escalated, never retried")
        elif refreshed["state"] == "queued":
            store.append({"kind": "retry", "task": tid, "actor": actor(),
                          "cause": f"transient failure, attempt {refreshed['attempts']} of "
                                   f"{taskmod.MAX_TRANSIENT_ATTEMPTS} — auto-requeued"})
            print(f"Requeued: {tid} (transient attempt {refreshed['attempts']})")
        else:
            store.append({"kind": "escalation", "task": tid, "actor": actor(),
                          "reason": "retries-exhausted",
                          "cause": f"{taskmod.MAX_TRANSIENT_ATTEMPTS} transient retries used — "
                                   "blocked pending Delivery Manager decision"})
            print(f"Blocked: {tid} (retries exhausted — escalated)")

    elif sub == "park":
        tid, f = _flags(rest)
        task = _require(tasks, tid)
        _guard(task, "parked")
        if not f.get("until"):
            sys.exit("usage: task park <id> --until YYYY-MM-DD [--note <text>]")
        store.append({"kind": "parked", "task": tid, "actor": actor(),
                      "until": f["until"],
                      "cause": f.get("note", "parked with resume date")})
        print(f"Parked: {tid} until {f['until']}")

    elif sub == "resume":
        tid, _ = _flags(rest)
        task = _require(tasks, tid)
        _guard(task, "resumed")
        store.append({"kind": "resumed", "task": tid, "actor": actor(),
                      "cause": "manual resume"})
        print(f"Queued: {tid}")

    elif sub == "cancel":
        tid, f = _flags(rest)
        task = _require(tasks, tid)
        _guard(task, "cancelled")
        store.append({"kind": "cancelled", "task": tid, "actor": actor(),
                      "cause": f.get("reason", "cancelled by authority")})
        print(f"Cancelled: {tid}")

    elif sub == "heartbeat":
        tid, _ = _flags(rest)
        task = _require(tasks, tid)
        _guard(task, "heartbeat")
        store.append({"kind": "heartbeat", "task": tid, "actor": actor(),
                      "cause": "liveness heartbeat (ADR-0006)"})
        print(f"Heartbeat: {tid}")

    elif sub == "show":
        tid, _ = _flags(rest)
        task = _require(tasks, tid)
        stale = " [STALE]" if taskmod.is_stale(task, taskmod.now_utc(), heartbeat_hours) else ""
        print(f"\n{task['id']}: {task['state']}{stale}")
        for key, value in sorted(task["brief"].items()):
            print(f"  {key}: {value}")
        print(f"  attempts: {task['attempts']} | rework: {task['rework_count']}"
              f" | since: {task['state_since']}")
        print(f"  history: {' -> '.join(task['history'])}\n")

    elif sub in ("list", "next"):
        now = taskmod.now_utc()
        if sub == "next":
            order = taskmod.schedule_order(tasks)
            print(f"Next: {order[0]['id']}" if order else "Next: (queue empty)")
            return
        if not tasks:
            print("No tasks. Create one: task create <id> --objective <text>")
            return
        print(f"\n{'ID':<20} {'STATE':<18} {'PRIO':<5} {'WORKER':<14} FLAGS")
        for t in sorted(tasks.values(), key=lambda t: (t["state"] in taskmod.TERMINAL,
                                                       t["brief"].get("priority", 100))):
            flags = []
            if taskmod.is_stale(t, now, heartbeat_hours):
                flags.append("STALE")
            if t["state"] == "parked":
                flags.append(f"until {t['parked_until']}")
            print(f"{t['id']:<20} {t['state']:<18} {t['brief'].get('priority', 100):<5} "
                  f"{t['brief'].get('worker', '-'):<14} {' '.join(flags)}")
        print()

    else:
        sys.exit(__doc__)


def cmd_init(path_arg, project=None):
    """Create a new project instance (SPEC-0003 FR-1)."""
    target = Path(path_arg).resolve()
    if (target / "contentos.json").exists():
        sys.exit(f"{target} is already a ContentOS instance.")
    name = project or target.name
    target.mkdir(parents=True, exist_ok=True)
    (target / "logs" / "events").mkdir(parents=True, exist_ok=True)
    (target / "artifacts").mkdir(exist_ok=True)
    (target / "contentos.json").write_text(json.dumps({
        "project": name,
        "framework_pin": framework_version(),
        "framework_repo": "https://github.com/LPintos14/ContentOS",
        "created": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }, indent=2) + "\n")
    (target / ".gitignore").write_text("# Derived snapshot cache — the event log is the truth\n.state.json\n")
    (target / "README.md").write_text(
        f"# {name}\n\nA ContentOS project instance (framework pin: {framework_version()}).\n\n"
        "Drive it with the framework's orchestrator:\n\n"
        "```bash\n"
        f"export CONTENTOS_PROJECT_ROOT={target}\n"
        "python3 <framework>/orchestrator/contentos.py status\n"
        "```\n\n"
        "- `logs/events/` — this project's append-only workflow history (committed).\n"
        "- `artifacts/` — this project's phase deliverables.\n"
        "- Upgrade the framework by bumping `framework_pin` in `contentos.json` (ADR-0005).\n")
    try:
        subprocess.run(["git", "init", "-q", str(target)], check=False)
    except OSError:
        pass
    print(f"Instance '{name}' created at {target} (framework pin: {framework_version()}).")
    print(f"Select it with: export CONTENTOS_PROJECT_ROOT={target}")


def parse_check_args(args):
    """check <id> [--evidence <ref>] -> (criterion, evidence) or None."""
    criterion, evidence = None, None
    rest = list(args)
    while rest:
        token = rest.pop(0)
        if token == "--evidence":
            if not rest:
                return None
            evidence = rest.pop(0)
        elif criterion is None:
            criterion = token
        else:
            return None
    return (criterion, evidence) if criterion else None


def main():
    args = sys.argv[1:]
    cmd = args[0] if args else "status"
    if cmd == "init" and len(args) >= 2:
        project = None
        rest = args[1:]
        if "--project" in rest:
            i = rest.index("--project")
            if i + 1 >= len(rest):
                sys.exit(__doc__)
            project = rest[i + 1]
            rest = rest[:i] + rest[i + 2:]
        if len(rest) != 1:
            sys.exit(__doc__)
        cmd_init(rest[0], project)
        return
    if cmd == "task":
        cmd_task(load_pipeline(), args[1:])
        return
    pipeline = load_pipeline()
    store = open_store(pipeline)
    migrate_if_needed(store, pipeline)
    if cmd == "status":
        cmd_status(pipeline, store)
    elif cmd == "check" and parse_check_args(args[1:]):
        criterion, evidence = parse_check_args(args[1:])
        cmd_check(pipeline, store, criterion, evidence, True)
    elif cmd == "uncheck" and len(args) == 2:
        cmd_check(pipeline, store, args[1], None, False)
    elif cmd == "approve":
        cmd_approve(pipeline, store)
    elif cmd == "advance":
        cmd_advance(pipeline, store)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
