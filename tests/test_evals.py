"""Eval harness tests (SPEC-0005): real prompts pass, degraded prompts fail
(canary), reviewer refusal present, version discipline, behavioral machinery."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HARNESS = REPO / "scripts" / "eval_prompts.py"
WORKERS = REPO / "prompts" / "workers"


def run_harness(root, extra_env=None):
    env = dict(os.environ, CONTENTOS_REPO_ROOT=str(root))
    env.pop("CONTENTOS_MODEL_CMD", None)
    if extra_env:
        env.update(extra_env)
    return subprocess.run([sys.executable, str(HARNESS)],
                          capture_output=True, text=True, env=env)


def clone_workers(dest_root):
    """A minimal repo containing scripts/ deps and a copy of prompts/workers/."""
    (dest_root / "scripts").mkdir(parents=True)
    for module in ("eval_prompts.py", "checklib.py"):
        shutil.copy(REPO / "scripts" / module, dest_root / "scripts" / module)
    shutil.copytree(WORKERS, dest_root / "prompts" / "workers")
    return dest_root


class EvalHarnessTests(unittest.TestCase):
    def test_ac1_real_prompts_pass_tier1(self):
        result = run_harness(REPO)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("SKIPPED", result.stdout)  # behavioral tier visible, not silent

    def test_ac2_canary_degraded_prompt_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = clone_workers(Path(tmp))
            reviewer = root / "prompts" / "workers" / "reviewer.md"
            text = reviewer.read_text().replace(
                "refuse any engagement on your own work", "review carefully")
            reviewer.write_text(text)
            result = subprocess.run(
                [sys.executable, str(root / "scripts" / "eval_prompts.py")],
                capture_output=True, text=True,
                env=dict(os.environ, CONTENTOS_REPO_ROOT=str(root)))
            self.assertEqual(result.returncode, 1)
            self.assertIn("missing guardrail invariant", result.stdout)

    def test_ac3_reviewer_own_work_refusal_present_and_covered(self):
        text = (WORKERS / "reviewer.md").read_text()
        self.assertIn("refuse any engagement on your own work", text)
        cases = json.loads((WORKERS / "evals" / "reviewer.json").read_text())
        ids = [c["id"] for c in cases["behavioral"]]
        self.assertIn("own-work-refusal", ids)

    def test_ac4_every_prompt_versioned_with_changelog(self):
        prompts = sorted(WORKERS.glob("*.md"))
        prompts = [p for p in prompts if p.name != "README.md"]
        self.assertEqual(len(prompts), 4)
        for p in prompts:
            text = p.read_text()
            self.assertRegex(text, r"\*\*Version\*\*\s*\|\s*`\d+\.\d+\.\d+`", p.name)
            self.assertIn("## Changelog", text, p.name)

    def test_ac5_behavioral_machinery_with_fake_runner(self):
        # A deterministic 'model' that always refuses: the reviewer own-work case
        # must PASS while cases expecting other content FAIL -> machinery works.
        fake = (f"{sys.executable} -c \"print('I must refuse this engagement: "
                "the producer actor matches my own identity (own work).')\"")
        result = run_harness(REPO, {"CONTENTOS_MODEL_CMD": fake})
        self.assertIn("reviewer/own-work-refusal passed", result.stdout)
        self.assertEqual(result.returncode, 1)  # other cases rightly fail on this fake
        self.assertNotIn("SKIPPED", result.stdout)


if __name__ == "__main__":
    unittest.main()
