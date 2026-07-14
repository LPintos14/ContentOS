#!/usr/bin/env python3
"""check-index: index freshness + learnings schema (SPEC-0006 FR-2, ADR-0011).

- Every artifacts/*.md (except README) is linked from artifacts/README.md.
- Every artifacts/learnings/LRN-*.md is linked from the learnings index.
- Every learning satisfies the schema: LRN id heading, Type, Date, Status,
  non-empty Sources, Tags, and the Learning/Why/How-to-apply body.

Usage: python3 scripts/check_index.py
Exit: 0 clean, 1 any violation.
"""
import re
from checklib import log, run

CHECK = "check-index"
REQUIRED_ROWS = ("**Type**", "**Date**", "**Status**", "**Sources**", "**Tags**")
REQUIRED_BODY = ("**Learning:**", "**Why:**", "**How to apply:**")


def indexed_links(index_path):
    if not index_path.exists():
        return None
    return set(re.findall(r"\]\(([^)#]+)\)", index_path.read_text(encoding="utf-8")))


def check_indexed(directory, index_path, pattern, failures):
    links = indexed_links(index_path)
    if links is None:
        log(CHECK, "ERROR", f"missing index: {index_path}")
        return failures + 1
    for doc in sorted(directory.glob(pattern)):
        if doc.name == "README.md":
            continue
        if doc.name not in links:
            log(CHECK, "ERROR", f"{doc.relative_to(directory.parent)} exists but is "
                                f"not linked from {index_path.name}")
            failures += 1
    return failures


def check_learning_schema(path, failures):
    text = path.read_text(encoding="utf-8")
    if not re.match(r"# LRN-\d{4}: ", text):
        log(CHECK, "ERROR", f"{path.name}: heading must be '# LRN-NNNN: <title>'")
        failures += 1
    for row in REQUIRED_ROWS:
        match = re.search(re.escape(row) + r"\s*\|\s*([^|\n]*)\|", text)
        if not match or not match.group(1).strip():
            log(CHECK, "ERROR", f"{path.name}: missing or empty field {row}")
            failures += 1
    for part in REQUIRED_BODY:
        if part not in text:
            log(CHECK, "ERROR", f"{path.name}: missing body section {part}")
            failures += 1
    return failures


def main(root):
    failures = 0
    artifacts = root / "artifacts"
    failures = check_indexed(artifacts, artifacts / "README.md", "*.md", failures)
    learnings = artifacts / "learnings"
    if learnings.exists():
        failures = check_indexed(learnings, learnings / "README.md", "LRN-*.md", failures)
        for entry in sorted(learnings.glob("LRN-*.md")):
            failures = check_learning_schema(entry, failures)
    return failures


if __name__ == "__main__":
    run(CHECK, main)
