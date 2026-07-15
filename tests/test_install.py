"""Installer test (ADR-0012): install.sh in local-clone mode produces a working
`contentos` command and installs the skill when ~/.claude exists."""
import os
import subprocess
import unittest
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


class InstallerTests(unittest.TestCase):
    def test_install_end_to_end(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            fake_home = tmp / "home"
            (fake_home / ".claude").mkdir(parents=True)  # Claude Code present
            env = dict(os.environ,
                       HOME=str(fake_home),
                       CONTENTOS_REPO=str(REPO),          # local clone mode
                       CONTENTOS_HOME=str(tmp / "framework"),
                       CONTENTOS_BIN=str(tmp / "bin"))
            result = subprocess.run(["sh", str(REPO / "install.sh")],
                                    capture_output=True, text=True, env=env)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

            shim = tmp / "bin" / "contentos"
            self.assertTrue(shim.exists() and os.access(shim, os.X_OK))
            # The skill was installed into the detected Claude home.
            skill = fake_home / ".claude" / "skills" / "contentos" / "SKILL.md"
            self.assertTrue(skill.exists())
            self.assertIn("Operating ContentOS", skill.read_text())

            # The shim works: init an instance and read its status via cwd detection.
            project = tmp / "demo-project"
            run = subprocess.run([str(shim), "init", str(project), "--project", "demo"],
                                 capture_output=True, text=True, env=env)
            self.assertEqual(run.returncode, 0, run.stderr)
            status = subprocess.run([str(shim), "status"], capture_output=True,
                                    text=True, env=env, cwd=str(project))
            self.assertEqual(status.returncode, 0, status.stderr)
            self.assertIn("Project: demo", status.stdout)

            # Re-run = upgrade path, still clean.
            rerun = subprocess.run(["sh", str(REPO / "install.sh")],
                                   capture_output=True, text=True, env=env)
            self.assertEqual(rerun.returncode, 0, rerun.stdout + rerun.stderr)
            self.assertIn("Upgrading", rerun.stdout)


if __name__ == "__main__":
    unittest.main()
