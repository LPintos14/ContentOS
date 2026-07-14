"""End-to-end fixture pipeline test (SPEC-0001 FR-6, AC-3): the golden path
blocked gate -> checks -> approve -> advance, run through the real CLI."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def make_fixture(root: Path):
    (root / "phases" / "one").mkdir(parents=True)
    for module in ("contentos.py", "gates.py", "core.py", "eventstore.py", "tasks.py"):
        shutil.copy(REPO / "orchestrator" / module, root / module)
    (root / "pipeline.json").write_text(json.dumps({
        "version": 1, "name": "fixture", "state_file": ".state.json",
        "events_file": "events.jsonl",
        "self_review": {"checks": [{"id": "sr-x", "text": "shared"}]},
        "phases": [
            {"id": "one", "number": 1, "rung": "design",
             "path": "phases/one", "manifest": "phase.json"},
            {"id": "two", "number": 2, "rung": "document",
             "path": "phases/one", "manifest": "phase.json"},
        ],
    }))
    (root / "phases" / "one" / "phase.json").write_text(json.dumps({
        "id": "one", "number": 1, "name": "One", "rung": "design",
        "self_review": True,
        "exit_criteria": [{"id": "done-it", "text": "did the thing"}],
        "gate": {"requires_all_criteria": True, "requires_approval": True,
                 "approver": "stakeholder"},
    }))


class PipelineEndToEnd(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = Path(self.dir.name)
        make_fixture(self.root)

    def tearDown(self):
        self.dir.cleanup()

    def cli(self, *args):
        import os
        env = dict(os.environ, CONTENTOS_PROJECT_ROOT=str(self.root))
        return subprocess.run(
            [sys.executable, str(self.root / "contentos.py"), *args],
            capture_output=True, text=True, env=env)

    def test_golden_path(self):
        out = self.cli("status").stdout
        self.assertIn("BLOCKED", out)

        self.assertEqual(self.cli("advance").returncode, 1)  # refuses while blocked

        bad = self.cli("check", "nonexistent")
        self.assertEqual(bad.returncode, 1)                  # unknown criterion rejected

        self.cli("check", "done-it")
        self.cli("approve")
        self.assertEqual(self.cli("advance").returncode, 1)  # self-review still missing

        no_evidence = self.cli("check", "sr-x")
        self.assertEqual(no_evidence.returncode, 1)          # sr checks demand evidence

        self.cli("check", "sr-x", "--evidence", "review-record.md")
        out = self.cli("status").stdout
        self.assertIn("PASSES", out)

        advance = self.cli("advance")
        self.assertEqual(advance.returncode, 0)
        self.assertIn("one -> two", advance.stdout)

        state = json.loads((self.root / ".state.json").read_text())
        self.assertEqual(state["current"], "two")


if __name__ == "__main__":
    unittest.main()
