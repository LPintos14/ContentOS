#!/usr/bin/env python3
"""run-checks: the full check battery (links, manifests, drift, secrets).

Runs every check as a subprocess so each logs independently; exits non-zero if any
fails. This is the command CI runs, and the pre-push battery from the Final Audit's
interim rule.

Usage: python3 scripts/run_checks.py
"""
import subprocess
import sys
from pathlib import Path

CHECKS = ["check_links.py", "validate_manifests.py", "check_drift.py", "check_secrets.py",
          "check_index.py", "audit_links.py"]


def main():
    here = Path(__file__).resolve().parent
    failed = []
    for script in CHECKS:
        result = subprocess.run([sys.executable, str(here / script)])
        if result.returncode != 0:
            failed.append(script)
    if failed:
        print(f"[run-checks] FAIL: {', '.join(failed)}")
        return 1
    print(f"[run-checks] OK: all {len(CHECKS)} checks clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
