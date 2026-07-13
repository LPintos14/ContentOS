#!/usr/bin/env python3
"""check-links: every internal markdown link resolves to an existing file.

Usage: python3 scripts/check_links.py
Exit: 0 clean, 1 any broken link. External (http/mailto) links are skipped.
"""
import re
from checklib import log, run

LINK = re.compile(r"\]\(([^)]+)\)")
SKIP_PREFIXES = ("http://", "https://", "mailto:")


def main(root):
    failures = 0
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.parts:
            continue
        for match in LINK.finditer(md.read_text(encoding="utf-8")):
            target = match.group(1).split("#")[0].strip()
            if not target or target.startswith(SKIP_PREFIXES):
                continue
            if not (md.parent / target).resolve().exists():
                log("check-links", "ERROR", f"{md.relative_to(root)} -> {target}")
                failures += 1
    return failures


if __name__ == "__main__":
    run("check-links", main)
