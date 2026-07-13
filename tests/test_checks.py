"""The check battery catches seeded defects and passes on the real repo
(SPEC-0001 AC-1, AC-2 — the canary criterion)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPTS = REPO / "scripts"


def run_check(script: str, root: Path):
    env = dict(os.environ, CONTENTOS_REPO_ROOT=str(root))
    return subprocess.run([sys.executable, str(SCRIPTS / script)],
                          capture_output=True, text=True, env=env)


def seed_minimal_repo(root: Path):
    """A tiny valid repo the checks pass on."""
    (root / "orchestrator" / "schemas").mkdir(parents=True)
    shutil.copy(REPO / "orchestrator" / "schemas" / "phase.schema.json",
                root / "orchestrator" / "schemas" / "phase.schema.json")
    (root / "phases" / "p1").mkdir(parents=True)
    manifest = {
        "id": "p-one", "number": 1, "name": "P One", "rung": "design",
        "exit_criteria": [{"id": "c-a", "text": "a"}],
        "gate": {"requires_all_criteria": True, "requires_approval": True},
    }
    (root / "phases" / "p1" / "phase.json").write_text(json.dumps(manifest))
    (root / "phases" / "p1" / "README.md").write_text(
        "# P One\n\n## Exit Criteria\n\n- [ ] a\n")
    (root / "orchestrator" / "pipeline.json").write_text(json.dumps({
        "version": 1, "name": "t",
        "phases": [{"id": "p-one", "number": 1, "rung": "design",
                    "path": "../phases/p1", "manifest": "phase.json"}],
    }))
    (root / "doc.md").write_text("see [readme](phases/p1/README.md)\n")


class CheckBattery(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = Path(self.dir.name)
        seed_minimal_repo(self.root)

    def tearDown(self):
        self.dir.cleanup()

    def test_clean_fixture_passes_all(self):
        for script in ("check_links.py", "validate_manifests.py",
                       "check_drift.py", "check_secrets.py"):
            result = run_check(script, self.root)
            self.assertEqual(result.returncode, 0, f"{script}: {result.stdout}")

    def test_broken_link_fails(self):
        (self.root / "doc.md").write_text("see [gone](nope/missing.md)\n")
        self.assertEqual(run_check("check_links.py", self.root).returncode, 1)

    def test_invalid_manifest_fails(self):
        mf = self.root / "phases" / "p1" / "phase.json"
        m = json.loads(mf.read_text())
        m["rung"] = "sprint"  # not a methodology rung
        mf.write_text(json.dumps(m))
        self.assertEqual(run_check("validate_manifests.py", self.root).returncode, 1)

    def test_manifest_unknown_field_fails(self):
        mf = self.root / "phases" / "p1" / "phase.json"
        m = json.loads(mf.read_text())
        m["surprise"] = True
        mf.write_text(json.dumps(m))
        self.assertEqual(run_check("validate_manifests.py", self.root).returncode, 1)

    def test_criteria_drift_fails(self):
        readme = self.root / "phases" / "p1" / "README.md"
        readme.write_text("# P One\n\n## Exit Criteria\n\n- [ ] a\n- [ ] extra\n")
        self.assertEqual(run_check("check_drift.py", self.root).returncode, 1)

    def test_planted_secret_fails(self):
        parts = ["ghp", "a" * 36]  # assembled so this test file stays clean itself
        (self.root / "doc.md").write_text(f"token = \"{'_'.join(parts)}\"\n")
        self.assertEqual(run_check("check_secrets.py", self.root).returncode, 1)

    def test_real_repo_is_clean(self):
        result = subprocess.run([sys.executable, str(SCRIPTS / "run_checks.py")],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
