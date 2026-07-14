#!/usr/bin/env python3
"""backup-mirror: the provider-loss hedge (Infrastructure Design §15; SPEC-0008).

Creates a dated `git bundle` of the repository (a complete, restorable mirror) and
VERIFIES it by cloning into a temp directory and comparing HEAD — an unverified backup
is a rumor. Run monthly per the backup table; the verification IS the restore drill.

Usage:
    python3 scripts/backup_mirror.py [target-dir]

Configuration:
    CONTENTOS_BACKUP_DIR  Target directory (default: ~/ContentOS-backups).
                          The positional argument overrides it.

The result (bundle path, verification verdict) is appended to the instance's alerts
stream as a `drill` event — DR test results are logged like everything else.
"""
import datetime
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
REPO = SCRIPTS.parent
sys.path.insert(0, str(REPO / "orchestrator"))
from eventstore import JsonlEventStore  # noqa: E402


def git(args, cwd):
    return subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True)


def main():
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else \
        Path(os.environ.get("CONTENTOS_BACKUP_DIR", Path.home() / "ContentOS-backups"))
    target.mkdir(parents=True, exist_ok=True)
    stamp = datetime.date.today().isoformat()
    bundle = target / f"contentos-{stamp}.bundle"

    head = git(["rev-parse", "HEAD"], REPO).stdout.strip()
    result = git(["bundle", "create", str(bundle), "--all"], REPO)
    if result.returncode != 0:
        print(f"[backup-mirror] FAIL: bundle creation: {result.stderr.strip()}")
        return 1

    # The restore drill: clone the bundle, compare HEAD.
    verified = False
    with tempfile.TemporaryDirectory() as tmp:
        clone = git(["clone", "-q", str(bundle), tmp + "/restore"], REPO)
        if clone.returncode == 0:
            restored = git(["rev-parse", "HEAD"], Path(tmp) / "restore").stdout.strip()
            verified = restored == head
    verdict = "verified" if verified else "VERIFICATION FAILED"

    events = JsonlEventStore(REPO / "logs" / "events" / "alerts.jsonl")
    events.append({"kind": "drill", "actor": os.environ.get("CONTENTOS_ACTOR", "operator"),
                   "drill": "backup-restore",
                   "cause": f"bundle {bundle.name} at {head[:7]} — {verdict}"})

    size_mb = bundle.stat().st_size / 1_048_576
    print(f"[backup-mirror] {verdict}: {bundle} ({size_mb:.1f} MiB, HEAD {head[:7]})")
    if verified:
        print("[backup-mirror] reminder: keep one copy offline (DR runbook).")
    return 0 if verified else 1


if __name__ == "__main__":
    sys.exit(main())
