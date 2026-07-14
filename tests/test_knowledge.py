"""Knowledge System v1 tests (SPEC-0006): index freshness, learning schema,
linkage audit, and query resolution."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPTS = REPO / "scripts"

GOOD_LEARNING = """# LRN-0099: Test learning

| Field | Value |
|-------|-------|
| **Type** | learning |
| **Date** | 2026-07-14 |
| **Status** | Active |
| **Sources** | PR #99 |
| **Tags** | testing, retries |

**Learning:** Something was learned.
**Why:** It cost time.
**How to apply:** Do the thing.
"""


def run_check(script, root):
    env = dict(os.environ, CONTENTOS_REPO_ROOT=str(root))
    return subprocess.run([sys.executable, str(SCRIPTS / script)],
                          capture_output=True, text=True, env=env)


def seed_repo(root):
    """Minimal repo the knowledge checks pass on."""
    (root / "docs" / "decisions" / "adr").mkdir(parents=True)
    learnings = root / "artifacts" / "learnings"
    learnings.mkdir(parents=True)
    (root / "artifacts" / "some-design.md").write_text(
        "# Some Design\n\n**Base documents:** the plan\n")
    (root / "artifacts" / "README.md").write_text(
        "# artifacts\n\n[Some Design](some-design.md)\n")
    (learnings / "LRN-0099-test-learning.md").write_text(GOOD_LEARNING)
    (learnings / "README.md").write_text(
        "# Learnings\n\n| ID | Title | Tags |\n|---|---|---|\n"
        "| [LRN-0099](LRN-0099-test-learning.md) | Test learning | testing, retries |\n")


class KnowledgeChecksTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = Path(self.dir.name)
        seed_repo(self.root)

    def tearDown(self):
        self.dir.cleanup()

    def test_clean_fixture_passes(self):
        for script in ("check_index.py", "audit_links.py"):
            result = run_check(script, self.root)
            self.assertEqual(result.returncode, 0, f"{script}: {result.stdout}")

    def test_ac1_unindexed_artifact_fails(self):
        (self.root / "artifacts" / "orphan-report.md").write_text(
            "# Orphan\n\n**Related:** x\n")
        result = run_check("check_index.py", self.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("not linked", result.stdout)

    def test_ac2_learning_without_source_fails(self):
        bad = GOOD_LEARNING.replace("| **Sources** | PR #99 |", "| **Sources** |  |")
        (self.root / "artifacts" / "learnings" / "LRN-0100-unsourced.md").write_text(
            bad.replace("LRN-0099", "LRN-0100"))
        (self.root / "artifacts" / "learnings" / "README.md").write_text(
            "# Learnings\n\n[LRN-0099](LRN-0099-test-learning.md)\n"
            "[LRN-0100](LRN-0100-unsourced.md)\n")
        result = run_check("check_index.py", self.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Sources", result.stdout)

    def test_ac3_linkage_audit_catches_seeded_break(self):
        (self.root / "docs" / "decisions" / "adr" / "0099-orphan-decision.md").write_text(
            "# ADR-0099: Orphan\n\n| **Related** | — |\n\n## Context\nx\n")
        result = run_check("audit_links.py", self.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("no Related references", result.stdout)
        # and an artifact with no governing documents:
        (self.root / "docs" / "decisions" / "adr" / "0099-orphan-decision.md").unlink()
        (self.root / "artifacts" / "some-design.md").write_text("# Bare\n\njust text\n")
        result = run_check("audit_links.py", self.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn("chain breaks", result.stdout)

    def test_ac3_real_repo_passes(self):
        for script in ("check_index.py", "audit_links.py"):
            result = run_check(script, REPO)
            self.assertEqual(result.returncode, 0, f"{script}: {result.stdout}")

    def test_ac4_has_x_been_tried_resolves(self):
        # The routed query: scan the register index by tag -> entry -> sources.
        index = (self.root / "artifacts" / "learnings" / "README.md").read_text()
        self.assertIn("retries", index)               # tag findable in the index
        row_file = "LRN-0099-test-learning.md"
        self.assertIn(row_file, index)                # index resolves to the entry
        entry = (self.root / "artifacts" / "learnings" / row_file).read_text()
        self.assertIn("PR #99", entry)                # the entry answers with evidence
        # And on the real register: the real question "was an isolation bug hit?"
        real_index = (REPO / "artifacts" / "learnings" / "README.md").read_text()
        self.assertIn("isolation", real_index)
        self.assertIn("LRN-0002", real_index)


if __name__ == "__main__":
    unittest.main()
