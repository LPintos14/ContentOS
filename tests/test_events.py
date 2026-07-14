"""Event sourcing tests (SPEC-0002): the store, the reducer, golden replay,
evidence enforcement, and legacy migration."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "orchestrator"))
import core                    # noqa: E402
from eventstore import JsonlEventStore  # noqa: E402


class EventStoreTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.store = JsonlEventStore(Path(self.dir.name) / "events.jsonl")

    def tearDown(self):
        self.dir.cleanup()

    def test_append_stamps_id_and_timestamp(self):
        e1 = self.store.append({"kind": "check", "actor": "t", "phase": "p", "criterion": "c", "cause": "x"})
        e2 = self.store.append({"kind": "approve", "actor": "t", "phase": "p", "cause": "y"})
        self.assertEqual((e1["event_id"], e2["event_id"]), (1, 2))
        self.assertIn("T", e1["timestamp"])  # ISO format

    def test_replay_roundtrip_in_order(self):
        for i in range(5):
            self.store.append({"kind": "check", "actor": "t", "phase": "p",
                               "criterion": f"c{i}", "cause": "x"})
        replayed = list(self.store.replay())
        self.assertEqual([e["criterion"] for e in replayed], [f"c{i}" for i in range(5)])
        self.assertEqual([e["event_id"] for e in replayed], [1, 2, 3, 4, 5])


class ReducerTests(unittest.TestCase):
    PIPELINE = {"phases": [{"id": "a"}, {"id": "b"}]}

    def test_check_approve_advance(self):
        events = [
            {"kind": "check", "phase": "a", "criterion": "c1"},
            {"kind": "check", "phase": "a", "criterion": "c2"},
            {"kind": "uncheck", "phase": "a", "criterion": "c2"},
            {"kind": "approve", "phase": "a"},
            {"kind": "advance", "from": "a", "to": "b"},
        ]
        state = core.derive_state(self.PIPELINE, events)
        self.assertEqual(state["current"], "b")
        self.assertEqual(state["phases"]["a"], {"checked": ["c1"], "approved": True})

    def test_migration_replaces_state(self):
        snapshot = {"current": "b", "phases": {"a": {"checked": ["c1"], "approved": True}}}
        events = [{"kind": "migration", "state": snapshot}]
        self.assertEqual(core.derive_state(self.PIPELINE, events), snapshot)


class CliEventTests(unittest.TestCase):
    """End-to-end over the real CLI: events emitted, golden replay, migration."""

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = Path(self.dir.name)
        for module in ("contentos.py", "gates.py", "core.py", "eventstore.py", "tasks.py"):
            shutil.copy(REPO / "orchestrator" / module, self.root / module)
        (self.root / "phases" / "one").mkdir(parents=True)
        (self.root / "phases" / "two").mkdir(parents=True)
        (self.root / "pipeline.json").write_text(json.dumps({
            "version": 1, "name": "fx", "state_file": ".state.json",
            "events_file": "events.jsonl",
            "self_review": {"checks": [{"id": "sr-x", "text": "shared"}]},
            "phases": [
                {"id": "one", "number": 1, "rung": "design", "path": "phases/one", "manifest": "phase.json"},
                {"id": "two", "number": 2, "rung": "document", "path": "phases/two", "manifest": "phase.json"},
            ]}))
        (self.root / "phases" / "one" / "phase.json").write_text(json.dumps({
            "id": "one", "number": 1, "name": "One", "rung": "design", "self_review": True,
            "exit_criteria": [{"id": "done-it", "text": "did it"}],
            "gate": {"requires_all_criteria": True, "requires_approval": True}}))
        (self.root / "phases" / "two" / "phase.json").write_text(json.dumps({
            "id": "two", "number": 2, "name": "Two", "rung": "document", "self_review": True,
            "exit_criteria": [{"id": "later", "text": "later work"}],
            "gate": {"requires_all_criteria": True, "requires_approval": True}}))

    def tearDown(self):
        self.dir.cleanup()

    def cli(self, *args):
        import os
        env = dict(os.environ, CONTENTOS_PROJECT_ROOT=str(self.root))
        return subprocess.run([sys.executable, str(self.root / "contentos.py"), *args],
                              capture_output=True, text=True, env=env)

    def events(self):
        path = self.root / "events.jsonl"
        if not path.exists():
            return []
        return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]

    def test_commands_emit_events_with_actor_and_cause(self):
        self.cli("check", "done-it")
        self.cli("approve")
        events = self.events()
        self.assertEqual([e["kind"] for e in events], ["check", "approve"])
        for e in events:
            self.assertTrue(e["actor"])
            self.assertTrue(e["cause"])
            self.assertTrue(e["timestamp"])

    def test_golden_replay_snapshot_is_disposable(self):
        self.cli("check", "done-it")
        self.cli("check", "sr-x", "--evidence", "rec.md")
        self.cli("approve")
        before = self.cli("status").stdout
        snapshot = self.root / ".state.json"
        self.assertTrue(snapshot.exists())
        snapshot.unlink()
        after = self.cli("status").stdout
        self.assertEqual(before, after)  # AC-2: the log alone reproduces state

    def test_evidence_required_for_review_checks_and_recorded(self):
        refused = self.cli("check", "sr-x")
        self.assertEqual(refused.returncode, 1)
        self.assertIn("evidence", refused.stderr + refused.stdout)
        self.cli("check", "sr-x", "--evidence", "artifacts/self-review.md")
        recorded = [e for e in self.events() if e["kind"] == "check"][-1]
        self.assertEqual(recorded["evidence"], "artifacts/self-review.md")

    def test_legacy_snapshot_migrates_once(self):
        legacy = {"current": "two", "phases": {"one": {"checked": ["done-it"], "approved": True}}}
        (self.root / ".state.json").write_text(json.dumps(legacy))
        out = self.cli("status").stdout
        self.assertIn("Phase 2", out)  # migrated state: current phase is 'two'
        migrations = [e for e in self.events() if e["kind"] == "migration"]
        self.assertEqual(len(migrations), 1)
        self.cli("status")
        migrations = [e for e in self.events() if e["kind"] == "migration"]
        self.assertEqual(len(migrations), 1)  # exactly once (AC-4)


if __name__ == "__main__":
    unittest.main()
