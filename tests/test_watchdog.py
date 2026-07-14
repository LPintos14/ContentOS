"""Watchdog v1 tests (SPEC-0007): stall alerting via the channel command, dedup,
critical escalation with ack, and the digest from real committed events."""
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
WATCHDOG = REPO / "scripts" / "watchdog.py"


def iso_days_ago(days, hours=0):
    dt = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=days, hours=hours)
    return dt.isoformat()


def write_events(path, events):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(e) + "\n" for e in events))


class WatchdogTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = Path(self.dir.name)
        (self.root / "logs" / "events").mkdir(parents=True)
        self.capture = self.root / "captured-alerts.txt"

    def tearDown(self):
        self.dir.cleanup()

    def run_wd(self, *args, alert_cmd=None):
        env = dict(os.environ, CONTENTOS_PROJECT_ROOT=str(self.root))
        env.pop("CONTENTOS_ALERT_CMD", None)
        if alert_cmd:
            env["CONTENTOS_ALERT_CMD"] = alert_cmd
        return subprocess.run([sys.executable, str(WATCHDOG), *args],
                              capture_output=True, text=True, env=env)

    def seed_stalled_task(self):
        base = iso_days_ago(6)
        write_events(self.root / "logs" / "events" / "tasks.jsonl", [
            {"event_id": 1, "timestamp": base, "kind": "created", "task": "t1",
             "actor": "x", "brief": {"objective": "o", "priority": 10}, "cause": "c"},
            {"event_id": 2, "timestamp": base, "kind": "briefed", "task": "t1",
             "actor": "x", "brief": {"worker": "engineer", "artifact": "a"}, "cause": "c"},
            {"event_id": 3, "timestamp": base, "kind": "queued", "task": "t1",
             "actor": "x", "cause": "c"},
        ])

    def alerts(self):
        path = self.root / "logs" / "events" / "alerts.jsonl"
        if not path.exists():
            return []
        return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]

    def test_ac1_stall_raises_one_alert_via_channel(self):
        self.seed_stalled_task()
        result = self.run_wd("scan", alert_cmd=f"cat >> {self.capture}")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("1 alert(s) raised", result.stdout)
        self.assertIn("Task stalled: t1", self.capture.read_text())
        raised = [e for e in self.alerts() if e["kind"] == "alert"]
        self.assertEqual(len(raised), 1)
        self.assertEqual(raised[0]["alert_id"], "task-stall:t1")

    def test_ac4_rescan_deduplicates(self):
        self.seed_stalled_task()
        self.run_wd("scan", alert_cmd=f"cat >> {self.capture}")
        result = self.run_wd("scan", alert_cmd=f"cat >> {self.capture}")
        self.assertIn("0 alert(s) raised", result.stdout)
        raised = [e for e in self.alerts() if e["kind"] == "alert"]
        self.assertEqual(len(raised), 1)

    def test_ac2_critical_unacked_escalates_once(self):
        write_events(self.root / "logs" / "events" / "alerts.jsonl", [
            {"event_id": 1, "timestamp": iso_days_ago(0, hours=2), "kind": "alert",
             "alert_id": "approval-overdue:t9", "severity": "critical",
             "actor": "watchdog", "title": "Approval overdue: t9", "cause": "seeded"},
        ])
        result = self.run_wd("scan", alert_cmd=f"cat >> {self.capture}")
        self.assertIn("1 alert(s) raised", result.stdout)
        self.assertIn("ESCALATED", self.capture.read_text())
        result = self.run_wd("scan", alert_cmd=f"cat >> {self.capture}")
        self.assertIn("0 alert(s) raised", result.stdout)  # escalates exactly once

    def test_ac2_acked_critical_does_not_escalate(self):
        write_events(self.root / "logs" / "events" / "alerts.jsonl", [
            {"event_id": 1, "timestamp": iso_days_ago(0, hours=2), "kind": "alert",
             "alert_id": "approval-overdue:t9", "severity": "critical",
             "actor": "watchdog", "title": "Approval overdue: t9", "cause": "seeded"},
        ])
        self.run_wd("ack", "approval-overdue:t9")
        result = self.run_wd("scan", alert_cmd=f"cat >> {self.capture}")
        self.assertIn("0 alert(s) raised", result.stdout)
        self.assertFalse(self.capture.exists())

    def test_stdout_channel_when_unconfigured(self):
        self.seed_stalled_task()
        result = self.run_wd("scan")
        self.assertIn("ALERT (stdout", result.stdout)

    def test_ac3_digest_from_real_committed_events(self):
        # Copy instance #0's real committed phase stream into the fixture instance.
        shutil.copy(REPO / "logs" / "events" / "phase-gates.jsonl",
                    self.root / "logs" / "events" / "phase-gates.jsonl")
        self.seed_stalled_task()
        result = self.run_wd("digest")
        self.assertEqual(result.returncode, 0, result.stderr)
        digests = list((self.root / "artifacts" / "digests").glob("digest-*.md"))
        self.assertEqual(len(digests), 1)
        text = digests[0].read_text()
        for section in ("## Phase pipeline", "## Task metrics", "## Alerts",
                        "## Knowledge register", "## Evidence-audit sample"):
            self.assertIn(section, text)
        self.assertIn("enterprise-review", text)      # real migrated state visible
        self.assertIn("Approval latency", text)
        self.assertIn("evidence", text.lower())


if __name__ == "__main__":
    unittest.main()
