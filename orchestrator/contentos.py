#!/usr/bin/env python3
"""ContentOS orchestrator — a minimal state machine over the phase pipeline.

It does not run the AI for you. It does the thing an autonomous workflow needs:
tracks where a project is, enforces each phase's exit gate, and refuses to advance
until the current rung is genuinely satisfied.

Zero dependencies — standard library only. Runs on any Python 3.

Usage:
    python contentos.py status              Show the current phase and its gate.
    python contentos.py check <criterion>   Mark an exit criterion satisfied.
    python contentos.py uncheck <criterion> Un-mark an exit criterion.
    python contentos.py approve             Record stakeholder approval of the artifact.
    python contentos.py advance             Move to the next phase (only if the gate passes).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PIPELINE = ROOT / "pipeline.json"


def load_json(path):
    return json.loads(Path(path).read_text())


def load_pipeline():
    return load_json(PIPELINE)


def state_path(pipeline):
    return ROOT / pipeline.get("state_file", ".state.json")


def load_state(pipeline):
    p = state_path(pipeline)
    if p.exists():
        return json.loads(p.read_text())
    # Fresh run: start at the first phase.
    return {"current": pipeline["phases"][0]["id"], "phases": {}}


def save_state(pipeline, state):
    state_path(pipeline).write_text(json.dumps(state, indent=2) + "\n")


def current_entry(pipeline, state):
    cur = state["current"]
    for entry in pipeline["phases"]:
        if entry["id"] == cur:
            return entry
    sys.exit(f"Unknown phase in state: {cur}")


def load_manifest(entry):
    return load_json(ROOT / entry["path"] / entry["manifest"])


def phase_state(state, phase_id):
    return state["phases"].setdefault(phase_id, {"checked": [], "approved": False})


def review_checks(pipeline, manifest):
    """The Self-Review checks that apply to this phase (empty unless self_review is on)."""
    if not manifest.get("self_review"):
        return []
    return pipeline.get("self_review", {}).get("checks", [])


def required_criteria(pipeline, manifest):
    """Every criterion this phase must satisfy: its own exit criteria plus, when the phase
    opts in, the shared Self-Review checks."""
    return list(manifest.get("exit_criteria", [])) + review_checks(pipeline, manifest)


def gate_passes(pipeline, manifest, ps):
    gate = manifest.get("gate", {})
    checked = set(ps["checked"])
    exit_ids = {c["id"] for c in manifest.get("exit_criteria", [])}
    review_ids = {c["id"] for c in review_checks(pipeline, manifest)}
    criteria_ok = (not gate.get("requires_all_criteria")) or exit_ids <= checked
    review_ok = review_ids <= checked  # self-review is mandatory whenever it applies
    approval_ok = (not gate.get("requires_approval")) or ps["approved"]
    return criteria_ok and review_ok and approval_ok


def cmd_status(pipeline, state):
    entry = current_entry(pipeline, state)
    manifest = load_manifest(entry)
    ps = phase_state(state, entry["id"])
    print(f"\nContentOS — current phase: {manifest['name']} "
          f"(Phase {manifest['number']}, rung: {manifest['rung']})\n")
    print("Exit criteria:")
    for c in manifest.get("exit_criteria", []):
        mark = "x" if c["id"] in ps["checked"] else " "
        print(f"  [{mark}] {c['id']}: {c['text']}")
    review = review_checks(pipeline, manifest)
    if review:
        print("\nSelf-Review gate (prompts/self-review.md):")
        for c in review:
            mark = "x" if c["id"] in ps["checked"] else " "
            print(f"  [{mark}] {c['id']}: {c['text']}")
    gate = manifest.get("gate", {})
    if gate.get("requires_approval"):
        mark = "x" if ps["approved"] else " "
        print(f"\n  [{mark}] approval by {gate.get('approver', 'stakeholder')}")
    print(f"\nGate: {'PASSES — ready to advance' if gate_passes(pipeline, manifest, ps) else 'BLOCKED'}\n")


def cmd_check(pipeline, state, criterion, value=True):
    entry = current_entry(pipeline, state)
    manifest = load_manifest(entry)
    valid = {c["id"] for c in required_criteria(pipeline, manifest)}
    if criterion not in valid:
        sys.exit(f"Unknown criterion '{criterion}'. Valid: {', '.join(sorted(valid))}")
    ps = phase_state(state, entry["id"])
    checked = set(ps["checked"])
    checked.add(criterion) if value else checked.discard(criterion)
    ps["checked"] = sorted(checked)
    save_state(pipeline, state)
    print(f"{'Checked' if value else 'Unchecked'}: {criterion}")


def cmd_approve(pipeline, state):
    entry = current_entry(pipeline, state)
    phase_state(state, entry["id"])["approved"] = True
    save_state(pipeline, state)
    print(f"Approval recorded for phase '{entry['id']}'.")


def cmd_advance(pipeline, state):
    entry = current_entry(pipeline, state)
    manifest = load_manifest(entry)
    ps = phase_state(state, entry["id"])
    if not gate_passes(pipeline, manifest, ps):
        sys.exit("Gate BLOCKED — cannot advance. Run 'status' to see what's missing.")
    idx = next(i for i, e in enumerate(pipeline["phases"]) if e["id"] == entry["id"])
    if idx + 1 >= len(pipeline["phases"]):
        print("This is the last registered phase. Nothing to advance to yet.")
        return
    nxt = pipeline["phases"][idx + 1]["id"]
    state["current"] = nxt
    save_state(pipeline, state)
    print(f"Advanced: {entry['id']} -> {nxt}")


def main():
    pipeline = load_pipeline()
    state = load_state(pipeline)
    args = sys.argv[1:]
    cmd = args[0] if args else "status"
    if cmd == "status":
        cmd_status(pipeline, state)
    elif cmd == "check" and len(args) == 2:
        cmd_check(pipeline, state, args[1], True)
    elif cmd == "uncheck" and len(args) == 2:
        cmd_check(pipeline, state, args[1], False)
    elif cmd == "approve":
        cmd_approve(pipeline, state)
    elif cmd == "advance":
        cmd_advance(pipeline, state)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
