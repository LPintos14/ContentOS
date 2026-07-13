#!/usr/bin/env python3
"""validate-manifests: pipeline.json and every phases/*/phase.json honor the
published phase manifest contract (orchestrator/schemas/phase.schema.json, REV-11b).

Stdlib-only validator implementing the schema's constraints; the schema file is the
authoritative contract — keep this validator in lockstep with it (its test does).

Usage: python3 scripts/validate_manifests.py
Exit: 0 clean, 1 any violation.
"""
import json
import re
from checklib import log, run

CHECK = "validate-manifests"
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RUNGS = {"think", "design", "document", "implement", "optimize", "scale", "automate", "autonomize"}
ALLOWED_TOP = {"_doc", "id", "number", "name", "rung", "role", "consumes",
               "self_review", "produces", "exit_criteria", "gate", "next"}


def err(path, msg, failures):
    log(CHECK, "ERROR", f"{path}: {msg}")
    return failures + 1


def validate_phase(path, m):
    f = 0
    for key in ("id", "number", "name", "rung", "exit_criteria", "gate"):
        if key not in m:
            f = err(path, f"missing required field '{key}'", f)
    for key in m:
        if key not in ALLOWED_TOP:
            f = err(path, f"unknown field '{key}'", f)
    if "id" in m and not (isinstance(m["id"], str) and KEBAB.match(m["id"])):
        f = err(path, f"id must be kebab-case, got {m.get('id')!r}", f)
    if "number" in m and not isinstance(m["number"], int):
        f = err(path, "number must be an integer", f)
    if "name" in m and not (isinstance(m["name"], str) and m["name"]):
        f = err(path, "name must be a non-empty string", f)
    if "rung" in m and m["rung"] not in RUNGS:
        f = err(path, f"rung must be one of {sorted(RUNGS)}, got {m.get('rung')!r}", f)
    if "self_review" in m and not isinstance(m["self_review"], bool):
        f = err(path, "self_review must be a boolean", f)
    if "next" in m and not (m["next"] is None or isinstance(m["next"], str)):
        f = err(path, "next must be a string or null", f)

    ec = m.get("exit_criteria")
    if ec is not None:
        if not (isinstance(ec, list) and ec):
            f = err(path, "exit_criteria must be a non-empty array", f)
        else:
            seen = set()
            for i, c in enumerate(ec):
                if not isinstance(c, dict) or set(c) != {"id", "text"}:
                    f = err(path, f"exit_criteria[{i}] must have exactly id and text", f)
                    continue
                if not KEBAB.match(c["id"]):
                    f = err(path, f"exit_criteria[{i}].id not kebab-case: {c['id']!r}", f)
                if not (isinstance(c["text"], str) and c["text"]):
                    f = err(path, f"exit_criteria[{i}].text must be non-empty", f)
                if c["id"] in seen:
                    f = err(path, f"duplicate criterion id {c['id']!r}", f)
                seen.add(c["id"])

    gate = m.get("gate")
    if gate is not None:
        if not isinstance(gate, dict):
            f = err(path, "gate must be an object", f)
        else:
            for key in ("requires_all_criteria", "requires_approval"):
                if not isinstance(gate.get(key), bool):
                    f = err(path, f"gate.{key} must be a boolean", f)
            for key in gate:
                if key not in {"requires_all_criteria", "requires_approval", "approver"}:
                    f = err(path, f"gate has unknown field '{key}'", f)
    return f


def validate_pipeline(path, p, root):
    f = 0
    for key in ("version", "name", "phases"):
        if key not in p:
            f = err(path, f"missing required field '{key}'", f)
    ids = []
    for i, entry in enumerate(p.get("phases", [])):
        for key in ("id", "number", "rung", "path", "manifest"):
            if key not in entry:
                f = err(path, f"phases[{i}] missing '{key}'", f)
        ids.append(entry.get("id"))
        mpath = (root / "orchestrator" / entry.get("path", "") / entry.get("manifest", "")).resolve()
        if not mpath.exists():
            f = err(path, f"phases[{i}] manifest not found: {mpath}", f)
        else:
            m = json.loads(mpath.read_text())
            if m.get("id") != entry.get("id"):
                f = err(path, f"phases[{i}] id {entry.get('id')!r} != manifest id {m.get('id')!r}", f)
    if len(ids) != len(set(ids)):
        f = err(path, "duplicate phase ids in pipeline", f)
    return f


def main(root):
    failures = 0
    schema = root / "orchestrator" / "schemas" / "phase.schema.json"
    if not schema.exists():
        return err(schema, "published schema missing (REV-11b contract)", failures)
    json.loads(schema.read_text())  # the contract itself must parse

    pipeline_path = root / "orchestrator" / "pipeline.json"
    try:
        pipeline = json.loads(pipeline_path.read_text())
        failures += validate_pipeline(pipeline_path, pipeline, root)
    except json.JSONDecodeError as e:
        failures = err(pipeline_path, f"invalid JSON: {e}", failures)

    for mf in sorted(root.glob("phases/*/phase.json")):
        try:
            failures += validate_phase(mf, json.loads(mf.read_text()))
        except json.JSONDecodeError as e:
            failures = err(mf, f"invalid JSON: {e}", failures)
    return failures


if __name__ == "__main__":
    run(CHECK, main)
