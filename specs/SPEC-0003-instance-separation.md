# SPEC-0003: Framework/Instance Separation (Milestone M3)

| Field | Value |
|-------|-------|
| **Status** | Approved |
| **Revision** | 1 |
| **Owner** | CTO |
| **Date** | 2026-07-13 |
| **Related** | Roadmap M3 (approved), REV-10, ARF-03, OQ-19, [ADR-0005](../docs/decisions/adr/0005-instance-pinning-by-declared-version.md) |

> Approval basis: the stakeholder-approved roadmap defines M3's charter (REV-10's
> repo-boundary separation). This SPEC concretizes it without expansion.

## 1. Summary

One framework checkout serves N project instances. `contentos.py init <path>` creates an
instance (own manifest, event log, artifacts, git repo); `CONTENTOS_PROJECT_ROOT`
selects which instance a command operates on; instances **pin** a framework version
(ADR-0005) and `status` surfaces pin/runtime mismatches. The framework repo itself
becomes **instance #0**, declared by its own manifest.

## 2. Problem & goals

- **Problem:** state, events, and artifacts live inside the framework repo — one clone =
  one project (ARF-03); "reusable for any project" is not yet true.
- **Goals:** G1 instances are self-contained (state + events + artifacts); G2 one
  framework serves many instances side-by-side; G3 upgrades are explicit, reviewed pin
  changes; G4 backward compatible — instance #0 (this repo) keeps working unchanged.
- **Non-goals:** per-instance pipeline customization (future, by trigger); remote
  instance creation; task engine (M4).

## 3. Requirements

- **FR-1** `init <path> [--project <name>]` creates: `contentos.json` (project name,
  framework pin, created timestamp), `logs/events/`, `artifacts/`, `.gitignore`
  (snapshot cache), `README.md`, and a git repository.
- **FR-2** Instance selection: `CONTENTOS_PROJECT_ROOT` env var; default = the framework
  repo root (instance #0 behavior, unchanged).
- **FR-3** All per-project files resolve against the instance root: event log
  (`logs/events/phase-gates.jsonl`), snapshot cache (`.state.json`), artifacts.
- **FR-4** Pinning per ADR-0005: `contentos.json` records the framework commit; `status`
  shows project + pin and **warns** (never blocks) on pin/runtime mismatch; upgrading =
  editing the pin in a reviewed instance commit.
- **FR-5** The framework repo carries a root `contentos.json` declaring instance #0
  (pin: `self`).
- **FR-6** Phase definitions and pipeline remain framework-owned; instances consume
  them read-only.
- **NFR-1** Zero dependencies (git invoked as the platform tool, best-effort).

## 4. Acceptance criteria

- [ ] AC-1 `init` creates a working instance: `status` against it shows a fresh Phase -1
      state with its own event log (test).
- [ ] AC-2 Two instances operate side-by-side from one framework clone without touching
      each other's state (test).
- [ ] AC-3 A pin mismatch produces a visible warning naming both versions; matching or
      `self` pins stay silent (test).
- [ ] AC-4 Instance #0 (this repo) passes: `status` still reports the migrated Phase 10
      state, from its own committed event log (test).
- [ ] AC-5 All prior tests remain green (fixtures updated to set the instance root
      explicitly).

## 5. Rollback & migration

- **Rollback:** revert the PR — instance repos already created remain valid directories
  (their data is theirs); the framework returns to single-project behavior.
- **Migration:** none for existing state (instance #0's log stays in place; FR-2 default
  preserves current paths). New projects use `init`.

## 6. Rollout & metrics

Single PR (`feat/m3-instance-separation`) → CI green → stakeholder approval → merge.
Success metric: a second project can start tomorrow without touching this repo.
