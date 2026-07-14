#!/usr/bin/env python3
"""audit-links: the navigation contract (knowledge design §6; SPEC-0006 FR-3).

From any point a reader must reach why (decision) <-> what (artifact) in bounded hops:
- every ADR (except the index) has a non-empty Related row;
- every design artifact in artifacts/ names its governing documents (a Related or
  Base documents line);
- every learning's file-path sources resolve to existing files (non-path sources like
  PR/commit references are accepted as-is).

Usage: python3 scripts/audit_links.py
Exit: 0 clean, 1 any chain break.
"""
import re
from checklib import log, run

CHECK = "audit-links"


def related_row(text):
    match = re.search(r"\*\*Related\*\*\s*\|\s*(.+?)\s*\|", text)
    return match.group(1).strip() if match else ""


def main(root):
    failures = 0

    for adr in sorted((root / "docs" / "decisions" / "adr").glob("0*.md")):
        text = adr.read_text(encoding="utf-8")
        related = related_row(text)
        if not related or related in ("—", "-"):
            log(CHECK, "ERROR", f"{adr.name}: ADR has no Related references — "
                                "a decision that governs nothing is unreachable")
            failures += 1

    for artifact in sorted((root / "artifacts").glob("*.md")):
        if artifact.name == "README.md":
            continue
        text = artifact.read_text(encoding="utf-8")
        # Audit-class artifacts reference their subject via Scope (the whole project
        # at a commit); design artifacts via Base documents/Related/Inputs.
        if not re.search(r"\*\*(Base documents?|Related|Inputs|Sources|Subject|Scope)[:*]", text):
            log(CHECK, "ERROR", f"{artifact.name}: artifact names no governing/base "
                                "documents — the why<->what chain breaks here")
            failures += 1

    learnings = root / "artifacts" / "learnings"
    if learnings.exists():
        for entry in sorted(learnings.glob("LRN-*.md")):
            text = entry.read_text(encoding="utf-8")
            sources = related_row(text.replace("**Sources**", "**Related**"))
            for ref in re.split(r"[;,]", sources):
                ref = ref.strip()
                if "/" in ref and " " not in ref and not ref.startswith(("http", "PR")):
                    if not (root / ref).exists():
                        log(CHECK, "ERROR",
                            f"{entry.name}: source path does not resolve: {ref}")
                        failures += 1
    return failures


if __name__ == "__main__":
    run(CHECK, main)
