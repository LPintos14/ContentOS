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
from eventstore import JsonlEventStore  # noqa: E402

ROOT = Path(__file__).resolve().parent
PIPELINE = ROOT / "pipeline.json"


def load_pipeline():
    return json.loads(PIPELINE.read_text())


def actor():
    return os.environ.get("CONTENTOS_ACTOR") or getpass.getuser()


def instance_root():
    """The project instance this command operates on (SPEC-0003 FR-2)."""
    env = os.environ.get("CONTENTOS_PROJECT_ROOT")
    if env:
        return Path(env).resolve()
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
