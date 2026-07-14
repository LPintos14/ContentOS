"""Backup/DR drill test (SPEC-0008): bundle created, restore verified, drill logged."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "backup_mirror.py"


class BackupDrillTests(unittest.TestCase):
    def test_bundle_created_and_restore_verified(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, CONTENTOS_ACTOR="test/drill")
            result = subprocess.run([sys.executable, str(SCRIPT), tmp],
                                    capture_output=True, text=True, env=env)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("verified", result.stdout)
            bundles = list(Path(tmp).glob("contentos-*.bundle"))
            self.assertEqual(len(bundles), 1)
            self.assertGreater(bundles[0].stat().st_size, 10_000)
        # The drill event landed on the alerts stream.
        events = [json.loads(l) for l in
                  (REPO / "logs" / "events" / "alerts.jsonl").read_text().splitlines()
                  if l.strip()]
        drills = [e for e in events if e["kind"] == "drill"]
        self.assertGreaterEqual(len(drills), 1)
        self.assertIn("verified", drills[-1]["cause"])


if __name__ == "__main__":
    unittest.main()
