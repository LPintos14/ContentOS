#!/usr/bin/env python3
"""check-drift: each phase README's exit-criteria checklist matches its manifest
(the ARF-06 / SR2-1 drift class, automated).

Compares the count of '- [ ]' items under the README's Exit Criteria section with the
manifest's exit_criteria length.

Usage: python3 scripts/check_drift.py
Exit: 0 clean, 1 any drift.
"""
import json
import re
from checklib import log, run

CHECKBOX = re.compile(r"^- \[ \]", re.M)


def main(root):
    failures = 0
    for phase_dir in sorted(root.glob("phases/*/")):
        manifest = phase_dir / "phase.json"
        readme = phase_dir / "README.md"
        if not manifest.exists() or not readme.exists():
            continue
        want = len(json.loads(manifest.read_text())["exit_criteria"])
        text = readme.read_text(encoding="utf-8")
        section = text.split("## Exit Criteria")[-1].split("\n## ")[0]
        got = len(CHECKBOX.findall(section))
        if want != got:
            log("check-drift", "ERROR",
                f"{phase_dir.name}: manifest has {want} criteria, README lists {got}")
            failures += 1
    return failures


if __name__ == "__main__":
    run("check-drift", main)
