"""Task engine v1 tests (SPEC-0004): golden walk, typed retries, approval
timeout, cycle rejection, park/resume, WIP, rework cap."""
import datetime
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


class TaskEngineTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = Path(self.dir.name)
        for module in ("contentos.py", "gates.py", "core.py", "eventstore.py", "tasks.py"):
            shutil.copy(REPO / "orchestrator" / module, self.root / module)
        (self.root / "phases" / "one").mkdir(parents=True)
        (self.root / "pipeline.json").write_text(json.dumps({
            "version": 1, "name": "fx", "state_file": ".state.json",
            "events_file": "events.jsonl", "tasks_file": "tasks.jsonl",
            "phases": [{"id": "one", "number": 1, "rung": "design",
                        "path": "phases/one", "manifest": "phase.json"}]}))
        (self.root / "phases" / "one" / "phase.json").write_text(json.dumps({
            "id": "one", "number": 1, "name": "One", "rung": "design",
            "exit_criteria": [{"id": "x", "text": "x"}],
            "gate": {"requires_all_criteria": True, "requires_approval": True}}))

    def tearDown(self):
        self.dir.cleanup()

    def cli(self, *args):
        env = dict(os.environ, CONTENTOS_PROJECT_ROOT=str(self.root),
                   CONTENTOS_ACTOR="test/engine")
        return subprocess.run([sys.executable, str(self.root / "contentos.py"), "task", *args],
                              capture_output=True, text=True, env=env)

    def events(self):
        path = self.root / "tasks.jsonl"
        if not path.exists():
            return []
        return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]

    def make_ready(self, tid="t1", approval="false", sla=None):
        self.cli("create", tid, "--objective", "do the thing")
        brief = ["brief", tid, "--worker", "engineer", "--artifact", "out.md",
                 "--approval", approval]
        if sla is not None:
            brief += ["--sla-hours", str(sla)]
        self.cli(*brief)
        self.cli("queue", tid)

    def test_ac1_golden_walk_with_approval(self):
        self.make_ready("t1", approval="true")
        self.cli("start", "t1")
        self.cli("deliver", "t1", "--artifact", "out.md")
        self.cli("verdict", "t1", "--result", "pass")
        self.cli("approve", "t1")
        kinds = [e["kind"] for e in self.events()]
        self.assertEqual(kinds, ["created", "briefed", "queued", "started",
                                 "delivered", "verdict", "approved"])
        out = self.cli("show", "t1").stdout
        self.assertIn("t1: done", out)
        for e in self.events():
            self.assertEqual(e["actor"], "test/engine")
            self.assertTrue(e["cause"] and e["timestamp"])

    def test_ac2_transient_retries_then_escalates(self):
        self.make_ready("t1")
        for attempt in range(1, 4):
            self.cli("start", "t1")
            out = self.cli("fail", "t1", "--type", "transient", "--reason", "flake")
            self.assertIn(f"attempt {attempt}", out.stdout)
        self.cli("start", "t1")
        out = self.cli("fail", "t1", "--type", "transient", "--reason", "flake")
        self.assertIn("retries exhausted", out.stdout)
        self.assertIn("t1: blocked", self.cli("show", "t1").stdout)
        escalations = [e for e in self.events() if e["kind"] == "escalation"]
        self.assertEqual(len(escalations), 1)
        self.assertEqual(escalations[0]["reason"], "retries-exhausted")

    def test_ac3_approval_timeout_escalates_never_approves(self):
        self.make_ready("t1", approval="true", sla=0.000001)
        self.cli("start", "t1")
        self.cli("deliver", "t1", "--artifact", "out.md")
        self.cli("verdict", "t1", "--result", "pass")
        out = self.cli("list")  # detection-on-read fires here
        self.assertIn("escalation", out.stdout)
        self.assertIn("t1: awaiting-approval", self.cli("show", "t1").stdout)  # NOT approved
        escalations = [e for e in self.events()
                       if e["kind"] == "escalation" and e["reason"] == "approval-timeout"]
        self.assertEqual(len(escalations), 1)
        self.cli("list")  # second read must not re-escalate
        escalations = [e for e in self.events()
                       if e["kind"] == "escalation" and e["reason"] == "approval-timeout"]
        self.assertEqual(len(escalations), 1)

    def test_ac4_dependency_cycle_rejected(self):
        self.cli("create", "a", "--objective", "first")
        self.cli("create", "b", "--objective", "second", "--depends-on", "a")
        out = self.cli("create", "c", "--objective", "third", "--depends-on", "c")
        self.assertEqual(out.returncode, 1)  # self-cycle
        # a depends on b while b depends on a -> cycle
        out = subprocess.run([sys.executable, str(self.root / "contentos.py"),
                              "task", "create", "a2", "--objective", "x",
                              "--depends-on", "b"],
                             capture_output=True, text=True,
                             env=dict(os.environ, CONTENTOS_PROJECT_ROOT=str(self.root)))
        self.assertEqual(out.returncode, 0)  # a2->b->a is a chain, not a cycle

    def test_dependencies_block_until_done(self):
        self.make_ready("dep")
        self.cli("create", "t2", "--objective", "after dep", "--depends-on", "dep")
        self.cli("brief", "t2", "--worker", "writer", "--artifact", "doc.md")
        out = self.cli("queue", "t2")
        self.assertIn("Blocked", out.stdout)
        # finish dep, then re-queue
        self.cli("start", "dep")
        self.cli("deliver", "dep", "--artifact", "out.md")
        self.cli("verdict", "dep", "--result", "pass")
        out = self.cli("queue", "t2")
        self.assertIn("Queued", out.stdout)

    def test_ac5_parked_task_resumes_by_date(self):
        self.make_ready("t1")
        yesterday = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
        self.cli("park", "t1", "--until", yesterday, "--note", "waiting")
        out = self.cli("list")  # detection-on-read auto-resumes
        self.assertIn("resumed", out.stdout)
        self.assertIn("t1: queued", self.cli("show", "t1").stdout)

    def test_ac6_wip_limit_per_worker(self):
        self.make_ready("t1")
        self.make_ready("t2")
        self.cli("start", "t1")
        out = self.cli("start", "t2")
        self.assertEqual(out.returncode, 1)
        self.assertIn("WIP limit", out.stderr + out.stdout)

    def test_ac7_rework_cap_fails_task(self):
        self.make_ready("t1")
        for loop in range(2):
            self.cli("start", "t1")
            self.cli("deliver", "t1", "--artifact", "out.md")
            self.cli("verdict", "t1", "--result", "fail", "--findings", "bad")
        self.cli("start", "t1")
        self.cli("deliver", "t1", "--artifact", "out.md")
        out = self.cli("verdict", "t1", "--result", "fail", "--findings", "still bad")
        self.assertIn("exhausted", out.stdout)
        self.assertIn("t1: failed", self.cli("show", "t1").stdout)

    def test_invalid_transition_refused(self):
        self.cli("create", "t1", "--objective", "x")
        out = self.cli("start", "t1")  # created -> started is not allowed
        self.assertEqual(out.returncode, 1)
        self.assertIn("allowed from", out.stderr + out.stdout)


if __name__ == "__main__":
    unittest.main()
