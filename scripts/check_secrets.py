#!/usr/bin/env python3
"""check-secrets: no credential-shaped strings in tracked text files.

Patterns: generic assignments (api_key/secret/token/password = long literal) and
known provider shapes (sk-, ghp_, github_pat_, AKIA). Fixture directories used by
tests are skipped via the ALLOW list.

Usage: python3 scripts/check_secrets.py
Exit: 0 clean, 1 any hit.
"""
import re
from checklib import log, run

PATTERNS = [
    re.compile(r"(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}['\"]", re.I),
    re.compile(r"\b(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[A-Z0-9]{16})\b"),
]
EXTENSIONS = {".md", ".json", ".py", ".yml", ".yaml", ".txt", ".sh"}
ALLOW_PARTS = {".git", "fixtures"}


def main(root):
    failures = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix not in EXTENSIONS:
            continue
        if ALLOW_PARTS & set(path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for pattern in PATTERNS:
                if pattern.search(line):
                    log("check-secrets", "ERROR",
                        f"{path.relative_to(root)}:{lineno} credential-shaped string")
                    failures += 1
    return failures


if __name__ == "__main__":
    run("check-secrets", main)
