"""Shared plumbing for the check battery: repo location and structured logging.

Configuration: CONTENTOS_REPO_ROOT overrides repo autodetection (defaults to the
parent of scripts/). All checks are stdlib-only and read-only.
"""
import os
import sys
from pathlib import Path


def repo_root() -> Path:
    env = os.environ.get("CONTENTOS_REPO_ROOT")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parent.parent


def log(check: str, level: str, message: str) -> None:
    print(f"[{check}] {level}: {message}")


def finish(check: str, failures: int) -> int:
    """Log the verdict line and return the exit code."""
    if failures:
        log(check, "FAIL", f"{failures} problem(s) found")
        return 1
    log(check, "OK", "clean")
    return 0


def run(check: str, main) -> None:
    """Standard entrypoint: run main(root) -> failures, exit accordingly."""
    root = repo_root()
    log(check, "INFO", f"repo: {root}")
    sys.exit(finish(check, main(root)))
