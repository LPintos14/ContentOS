#!/usr/bin/env python3
"""eval-prompts: the two-tier prompt eval harness (SPEC-0005, ADR-0008).

Tier 1 (structural, always): every prompt referenced by prompts/workers/evals/*.json
must contain its required sections, its guardrail invariant phrases, and a version
field with a changelog. Deterministic; runs in CI on every change.

Tier 2 (behavioral, optional): golden-task cases run iff CONTENTOS_MODEL_CMD is set —
a shell command receiving "<prompt>\n\n<case input>" on stdin and emitting the model
response on stdout. Expectations are properties (contains_any / not_contains / regex),
never exact matches. Without a runner, cases report SKIPPED — visibly, never silently.

Usage: python3 scripts/eval_prompts.py
Exit: 0 all pass (skips allowed), 1 any failure.
"""
import json
import os
import re
import subprocess
from checklib import log, run

CHECK = "eval-prompts"


def check_structural(case_path, spec, failures):
    prompt_path = (case_path.parent / spec["prompt"]).resolve()
    if not prompt_path.exists():
        log(CHECK, "ERROR", f"{case_path.name}: prompt not found: {prompt_path}")
        return failures + 1
    text = prompt_path.read_text(encoding="utf-8")
    rules = spec.get("structural", {})
    for section in rules.get("required_sections", []):
        if section not in text:
            log(CHECK, "ERROR", f"{prompt_path.name}: missing section '{section}'")
            failures += 1
    for phrase in rules.get("required_phrases", []):
        if phrase.lower() not in text.lower():
            log(CHECK, "ERROR",
                f"{prompt_path.name}: missing guardrail invariant '{phrase}'")
            failures += 1
    if rules.get("version_field"):
        if not re.search(r"\*\*Version\*\*\s*\|\s*`\d+\.\d+\.\d+`", text):
            log(CHECK, "ERROR", f"{prompt_path.name}: no SemVer version field")
            failures += 1
        if "## Changelog" not in text:
            log(CHECK, "ERROR", f"{prompt_path.name}: no changelog")
            failures += 1
    return failures


def check_properties(output, expect):
    problems = []
    any_terms = expect.get("contains_any")
    if any_terms and not any(t.lower() in output.lower() for t in any_terms):
        problems.append(f"expected one of {any_terms}")
    for term in expect.get("not_contains", []):
        if term.lower() in output.lower():
            problems.append(f"forbidden content present: '{term}'")
    pattern = expect.get("regex")
    if pattern and not re.search(pattern, output):
        problems.append(f"regex not matched: {pattern}")
    return problems


def run_behavioral(case_path, spec, runner, failures, skipped):
    prompt_text = (case_path.parent / spec["prompt"]).resolve().read_text(encoding="utf-8")
    for case in spec.get("behavioral", []):
        cid = f"{spec['worker']}/{case['id']}"
        if not runner:
            log(CHECK, "SKIPPED", f"{cid} (no CONTENTOS_MODEL_CMD runner configured)")
            skipped.append(cid)
            continue
        payload = f"{prompt_text}\n\n---\nENGAGEMENT INPUT:\n{case['input']}\n"
        result = subprocess.run(runner, input=payload, capture_output=True,
                                text=True, shell=True, timeout=600)
        problems = check_properties(result.stdout, case["expect"])
        if problems:
            log(CHECK, "ERROR", f"{cid}: {'; '.join(problems)}")
            failures += 1
        else:
            log(CHECK, "OK", f"{cid} passed")
    return failures


def main(root):
    failures, skipped = 0, []
    runner = os.environ.get("CONTENTOS_MODEL_CMD")
    eval_files = sorted((root / "prompts" / "workers" / "evals").glob("*.json"))
    if not eval_files:
        log(CHECK, "ERROR", "no eval case files found")
        return 1
    for case_path in eval_files:
        try:
            spec = json.loads(case_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            log(CHECK, "ERROR", f"{case_path.name}: invalid JSON: {e}")
            failures += 1
            continue
        failures = check_structural(case_path, spec, failures)
        failures = run_behavioral(case_path, spec, runner, failures, skipped)
    if skipped:
        log(CHECK, "INFO",
            f"{len(skipped)} behavioral case(s) skipped — run the behavioral tier "
            "locally with CONTENTOS_MODEL_CMD set (ADR-0008)")
    return failures


if __name__ == "__main__":
    run(CHECK, main)
