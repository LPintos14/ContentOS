"""Gate logic — pure functions, no IO (SPEC-0002 FR-3, resolving ARF-09).

A phase's gate passes when its own exit criteria, the inherited self-review checks
(when the phase opts in), and the required approval are all satisfied.
"""


def review_checks(pipeline, manifest):
    """The Self-Review checks that apply to this phase (empty unless opted in)."""
    if not manifest.get("self_review"):
        return []
    return pipeline.get("self_review", {}).get("checks", [])


def required_criteria(pipeline, manifest):
    """Everything this phase must satisfy: own criteria plus inherited checks."""
    return list(manifest.get("exit_criteria", [])) + review_checks(pipeline, manifest)


def review_check_ids(pipeline, manifest):
    return {c["id"] for c in review_checks(pipeline, manifest)}


def gate_passes(pipeline, manifest, phase_state):
    gate = manifest.get("gate", {})
    checked = set(phase_state["checked"])
    exit_ids = {c["id"] for c in manifest.get("exit_criteria", [])}
    review_ids = review_check_ids(pipeline, manifest)
    criteria_ok = (not gate.get("requires_all_criteria")) or exit_ids <= checked
    review_ok = review_ids <= checked  # self-review is mandatory whenever it applies
    approval_ok = (not gate.get("requires_approval")) or phase_state["approved"]
    return criteria_ok and review_ok and approval_ok
