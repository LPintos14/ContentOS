"""Unit tests for the orchestrator's gate logic (SPEC-0001 FR-6; module split per SPEC-0002 FR-3)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "orchestrator"))
import gates as contentos  # noqa: E402  (gate logic lives in gates.py since M2)

PIPELINE = {
    "self_review": {
        "checks": [
            {"id": "sr-one", "text": "first shared check"},
            {"id": "sr-two", "text": "second shared check"},
        ]
    }
}

MANIFEST = {
    "self_review": True,
    "exit_criteria": [
        {"id": "crit-a", "text": "criterion a"},
        {"id": "crit-b", "text": "criterion b"},
    ],
    "gate": {"requires_all_criteria": True, "requires_approval": True},
}


def ps(checked=(), approved=False):
    return {"checked": sorted(checked), "approved": approved}


class GateLogic(unittest.TestCase):
    def test_blocked_when_nothing_checked(self):
        self.assertFalse(contentos.gate_passes(PIPELINE, MANIFEST, ps()))

    def test_blocked_without_self_review(self):
        state = ps(["crit-a", "crit-b"], approved=True)
        self.assertFalse(contentos.gate_passes(PIPELINE, MANIFEST, state))

    def test_blocked_without_approval(self):
        state = ps(["crit-a", "crit-b", "sr-one", "sr-two"], approved=False)
        self.assertFalse(contentos.gate_passes(PIPELINE, MANIFEST, state))

    def test_passes_when_complete(self):
        state = ps(["crit-a", "crit-b", "sr-one", "sr-two"], approved=True)
        self.assertTrue(contentos.gate_passes(PIPELINE, MANIFEST, state))

    def test_self_review_not_required_when_opted_out(self):
        manifest = dict(MANIFEST, self_review=False)
        state = ps(["crit-a", "crit-b"], approved=True)
        self.assertTrue(contentos.gate_passes(PIPELINE, manifest, state))

    def test_required_criteria_includes_inherited_checks(self):
        ids = [c["id"] for c in contentos.required_criteria(PIPELINE, MANIFEST)]
        self.assertEqual(ids, ["crit-a", "crit-b", "sr-one", "sr-two"])

    def test_opted_out_phase_inherits_nothing(self):
        manifest = dict(MANIFEST, self_review=False)
        ids = [c["id"] for c in contentos.required_criteria(PIPELINE, manifest)]
        self.assertEqual(ids, ["crit-a", "crit-b"])

    def test_approval_not_required_when_gate_says_so(self):
        manifest = dict(MANIFEST)
        manifest["gate"] = {"requires_all_criteria": True, "requires_approval": False}
        state = ps(["crit-a", "crit-b", "sr-one", "sr-two"])
        self.assertTrue(contentos.gate_passes(PIPELINE, manifest, state))


if __name__ == "__main__":
    unittest.main()
