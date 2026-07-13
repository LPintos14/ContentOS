#!/usr/bin/env python3
"""ContentOS orchestrator — event-sourced gate keeper for the phase pipeline.

Every state-changing command appends an event (actor, timestamp, cause, evidence) to
the append-only log; current state is derived by replay (the log wins — the snapshot
file is a non-authoritative cache). See ADR-0004 and SPEC-0002.

Zero dependencies — standard library only. Runs on any Python 3.

Usage:
    python contentos.py status                         Show the current phase and gate.
    python contentos.py check <id> [--evidence <ref>]  Mark a criterion satisfied.
                                                       Evidence REQUIRED for self-review
                                                       checks (sr-*), optional otherwise.
    python contentos.py uncheck <id>                   Un-mark a criterion.
    python contentos.py approve                        Record stakeholder approval.
    python contentos.py advance                        Move to the next phase (gate must pass).

Configuration:
    CONTENTOS_ACTOR   Actor recorded on events (default: OS user). Target format per
                      ER-04: org/project/role/instance — plain names accepted today.
    Event log path:   pipeline.json -> "events_file" (relative to this directory).
"""
import getpass
import json
import os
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


def open_store(pipeline):
    rel = pipeline.get("events_file", "../logs/events/phase-gates.jsonl")
    return JsonlEventStore((ROOT / rel).resolve())


def migrate_if_needed(store, pipeline):
    """Import a legacy snapshot as a single migration event (SPEC-0002 FR-7)."""
    if store.exists():
        return
    legacy = ROOT / pipeline.get("state_file", ".state.json")
    if legacy.exists():
        snapshot = json.loads(legacy.read_text())
        store.append({
            "kind": "migration", "actor": actor(),
            "cause": "import of legacy snapshot .state.json (pre-event-log state)",
            "state": snapshot,
        })


def current_state(store, pipeline):
    return core.derive_state(pipeline, store.replay())


def write_cache(pipeline, state):
    """Non-authoritative snapshot for human inspection. Never read as truth."""
    cache = ROOT / pipeline.get("state_file", ".state.json")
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
    pipeline = load_pipeline()
    store = open_store(pipeline)
    migrate_if_needed(store, pipeline)
    args = sys.argv[1:]
    cmd = args[0] if args else "status"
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
