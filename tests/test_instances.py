"""Instance separation tests (SPEC-0003): init, side-by-side isolation, pin
warnings, and instance #0 backward compatibility."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CLI = REPO / "orchestrator" / "contentos.py"


def cli(instance_root, *args):
    env = dict(os.environ, CONTENTOS_PROJECT_ROOT=str(instance_root))
    return subprocess.run([sys.executable, str(CLI), *args],
                          capture_output=True, text=True, env=env)


class InstanceTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.base = Path(self.dir.name)

    def tearDown(self):
        self.dir.cleanup()

    def init(self, name):
        target = self.base / name
        result = subprocess.run([sys.executable, str(CLI), "init", str(target)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return target

    def test_init_creates_working_instance(self):
        inst = self.init("proj-a")
        manifest = json.loads((inst / "contentos.json").read_text())
        self.assertEqual(manifest["project"], "proj-a")
        self.assertTrue(manifest["framework_pin"])
        self.assertTrue((inst / "logs" / "events").is_dir())
        self.assertTrue((inst / "artifacts").is_dir())
        # AC-1: status runs against the fresh instance — Phase -1, its own state.
        out = cli(inst, "status")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("Strategic Discovery", out.stdout)
        self.assertIn("proj-a", out.stdout)

    def test_init_refuses_existing_instance(self):
        inst = self.init("proj-a")
        result = subprocess.run([sys.executable, str(CLI), "init", str(inst)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)

    def test_two_instances_are_isolated(self):
        a, b = self.init("proj-a"), self.init("proj-b")
        cli(a, "check", "all-areas-explored")
        out_a = cli(a, "status").stdout
        out_b = cli(b, "status").stdout
        self.assertIn("[x] all-areas-explored", out_a)
        self.assertIn("[ ] all-areas-explored", out_b)   # AC-2: B untouched
        self.assertTrue((a / "logs" / "events" / "phase-gates.jsonl").exists())
        self.assertFalse((b / "logs" / "events" / "phase-gates.jsonl").exists())

    def test_pin_mismatch_warns(self):
        inst = self.init("proj-a")
        manifest = json.loads((inst / "contentos.json").read_text())
        manifest["framework_pin"] = "0000000"
        (inst / "contentos.json").write_text(json.dumps(manifest))
        out = cli(inst, "status").stdout
        self.assertIn("WARNING", out)                    # AC-3: mismatch surfaces
        self.assertIn("0000000", out)
        # Matching pin stays silent: restore to running version.
        running = subprocess.run(["git", "-C", str(REPO), "rev-parse", "--short", "HEAD"],
                                 capture_output=True, text=True).stdout.strip()
        manifest["framework_pin"] = running
        (inst / "contentos.json").write_text(json.dumps(manifest))
        self.assertNotIn("WARNING", cli(inst, "status").stdout)

    def test_cwd_autodetection_without_env(self):
        # ADR-0012: `cd my-project && contentos status` — no env var needed.
        inst = self.init("proj-a")
        env = {k: v for k, v in os.environ.items() if k != "CONTENTOS_PROJECT_ROOT"}
        out = subprocess.run([sys.executable, str(CLI), "status"],
                             capture_output=True, text=True, env=env,
                             cwd=str(inst / "artifacts"))  # even from a subdirectory
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("Project: proj-a", out.stdout)
        self.assertIn("Strategic Discovery", out.stdout)

    def test_instance_zero_backward_compatible(self):
        # AC-4: no env var -> the framework repo is the instance; its committed
        # event log yields the migrated meta-state (currently the last phase).
        env = {k: v for k, v in os.environ.items() if k != "CONTENTOS_PROJECT_ROOT"}
        out = subprocess.run([sys.executable, str(CLI), "status"],
                             capture_output=True, text=True, env=env)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("ContentOS — current phase:", out.stdout)
        self.assertIn("Project: ContentOS", out.stdout)  # instance #0 manifest
        self.assertNotIn("WARNING", out.stdout)          # pin 'self' never warns


if __name__ == "__main__":
    unittest.main()
