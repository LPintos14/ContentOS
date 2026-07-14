# scripts

**Purpose:** the framework's committed check battery (SPEC-0001 / milestone M1) — the
machinery behind the [quality gates](../docs/foundation/quality-standards.md). Stdlib
Python 3 only; all checks are read-only.

## Contents

| Script | Enforces | Fails when |
|--------|----------|-----------|
| `check_links.py` | Documentation integrity | Any internal markdown link is broken |
| `validate_manifests.py` | The plugin contract ([phase.schema.json](../orchestrator/schemas/phase.schema.json), REV-11b) | Any manifest violates the schema, or pipeline entries mismatch manifests |
| `check_drift.py` | ARF-06 (one source of truth) | A phase README's exit-criteria list disagrees with its manifest |
| `check_secrets.py` | Secrets policy | A credential-shaped string appears in tracked text |
| `run_checks.py` | All of the above | Any check fails |
| `eval_prompts.py` | Eval-gated prompt changes ([ADR-0008](../docs/decisions/adr/0008-two-tier-eval-harness.md)) | A prompt loses a section/guardrail invariant/version (Tier 1, CI); a behavioral golden task fails (Tier 2, with `CONTENTOS_MODEL_CMD`) |
| `check_index.py` | Index freshness + learnings schema ([ADR-0011](../docs/decisions/adr/0011-learnings-one-file-per-entry.md)) | An artifact/learning exists unindexed, or a learning lacks sources/fields |
| `audit_links.py` | The decision↔artifact navigation contract (knowledge design §6) | An ADR relates to nothing, an artifact names no governing docs, or a learning's source path doesn't resolve |
| `watchdog.py` | Nothing fails silently (SPEC-0007; not a CI gate — an operational reader: `scan`/`ack`/`digest`) | n/a — raises alerts and writes digests; see the [runbook](../docs/guides/monitoring-runbook.md) |
| `backup_mirror.py` | The provider-loss hedge (SPEC-0008; monthly) | The restore verification fails — at that moment you have no backup; fix first ([DR runbook](../docs/guides/disaster-recovery-runbook.md)) |
| `checklib.py` | (shared plumbing: repo root + structured logging) | — |

## Usage

```bash
# The full battery (what CI runs, and the pre-push rule):
python3 scripts/run_checks.py

# One check, e.g. links only:
python3 scripts/check_links.py
```

Example output:

```
[check-links] INFO: repo: /path/to/ContentOS
[check-links] OK: clean
...
[run-checks] OK: all 4 checks clean
```

## Configuration

| Variable | Default | Meaning |
|----------|---------|---------|
| `CONTENTOS_REPO_ROOT` | parent of `scripts/` | Repo to check (used by tests and multi-instance setups) |

## Conventions

- Every check logs `[name] LEVEL: message` lines and exits 0 (clean) / 1 (failures).
- New checks: add the script, register it in `run_checks.py` and `.github/workflows/ci.yml`,
  and map it to its gate in [quality-standards.md](../docs/foundation/quality-standards.md).
- The validator implements the published schema; its lockstep is covered by
  `tests/test_checks.py`.
