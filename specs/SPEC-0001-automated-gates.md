# SPEC-0001: Automated Gates (Milestone M1)

| Field | Value |
|-------|-------|
| **Status** | Approved |
| **Revision** | 1 |
| **Owner** | CTO |
| **Date** | 2026-07-11 |
| **Related** | Roadmap M1 (approved 2026-07-11), Final Audit conditions (approved), REV-11b, ARF-02, ARF-06, OQ-3/ADR-0003 |

> Approval basis: the stakeholder-approved Implementation Roadmap defines M1's charter,
> and the approved Final Audit mandates M1 first; this SPEC concretizes that charter
> without expanding it.

## 1. Summary

Commit the framework's quality checks as scripts, run them plus orchestrator tests in
GitHub Actions on every push/PR, publish the `phase.json` JSON Schema as the plugin
contract (REV-11b), protect `main`, and ratify the platform choice (ADR-0003). After
this milestone, the handbook's gates are enforced by machinery.

## 2. Problem & goals

- **Problem:** every documented gate runs on session discipline (FA-01/FA-02).
- **Goals:** G1 checks committed and repeatable; G2 CI enforces them on every change;
  G3 `main` accepts only PRs with green checks; G4 the manifest contract is published.
- **Non-goals:** event log, evidence flags, task engine (M2+); product code; any new
  check not already documented.

## 3. Requirements

- **FR-1** `scripts/check_links.py` — fails on any broken internal markdown link.
- **FR-2** `scripts/validate_manifests.py` — validates `pipeline.json` + every
  `phases/*/phase.json` against `orchestrator/schemas/phase.schema.json` (published,
  versioned — the plugin contract).
- **FR-3** `scripts/check_drift.py` — fails when a phase README's exit-criteria checklist
  count differs from its manifest.
- **FR-4** `scripts/check_secrets.py` — fails on generic/provider secret patterns.
- **FR-5** `scripts/run_checks.py` — runs FR-1..4, structured log lines, non-zero exit on
  any failure.
- **FR-6** `tests/` — unit tests for orchestrator gate logic + an end-to-end fixture
  pipeline test (gate blocks → checks → approve → advance).
- **FR-7** `.github/workflows/ci.yml` — runs FR-5 + FR-6 on push and pull_request.
- **FR-8** Branch protection on `main`: PRs only, CI check required.
- **FR-9** ADR-0003 records the GitHub platform decision (closes OQ-3).
- **NFR-1** Zero dependencies (stdlib Python 3), consistent with the orchestrator.
- **NFR-2** Battery runtime < 60 s on this repo.

## 4. Acceptance criteria

- [ ] AC-1 A broken link, schema violation, criteria drift, or planted secret each fail
      the battery (verified by fixture tests).
- [ ] AC-2 All checks green on the repository as-is.
- [ ] AC-3 Orchestrator tests pass locally and in CI.
- [ ] AC-4 Direct push to `main` is rejected after FR-8.
- [ ] AC-5 The schema file exists, is versioned, and `validate_manifests` enforces it.
- [ ] AC-6 ADR-0003 accepted and indexed.

## 5. Rollback & migration

- **Rollback:** revert the PR; disable the workflow file; branch protection toggled off
  by the repo owner. All additive — no data at risk.
- **Migration:** none required (no state or format changes).

## 6. Rollout & metrics

Single PR (`feat/m1-automated-gates`) → review → stakeholder approval → merge → enable
protection → verify AC-4. Success metric: zero unchecked merges from this point on.
