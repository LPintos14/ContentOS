# Implementation Roadmap

**Project:** ContentOS
**Planner:** Chief Software Architect (CTO)
**Date:** 2026-07-11
**Base documents:** All approved designs, phases 1–7 (architecture review, organization, executives, workers, engine, knowledge, infrastructure)
**Status:** Approved

---

## 1. Executive Summary

Eight milestones take ContentOS from approved design to an operating, self-governing
framework. The ordering logic is **risk-reduction first**: M1 (automated gates) makes
every later milestone safer to land; M2 (event-sourced core) creates the trust
substrate; M3 (instance separation) makes the framework genuinely reusable; M4 (task
engine) turns designs into runtime. M5–M7 then parallelize onto that base, and M8 closes
governance. **All 33 open items** from phases 1–7 (9 ARF, 3 REV implementation tickets,
19 OQ, plus ARF-01/REV-1..7 already resolved in design) are traced in §4 — assigned,
deferred-with-trigger, or done. Nothing fell off the table.

First value lands at M1: from that merge onward, the gates the handbook promises are
enforced by machinery, not goodwill.

## 2. Milestone Map

```
M1 (Gates/CI)
 ├──▶ M2 (Event core) ──▶ M3 (Instances) ──▶ M4 (Task engine) ──▶ M7 (Watchdog)
 ├──▶ M5 (Workers/evals) ────────────────────────┘ (integration part)
 ├──▶ M6 (Knowledge v1)
 └──▶ M8 (Governance closeout — rolling, final items after M7)
```

| # | Milestone | Difficulty | Depends on | Closes |
|---|-----------|-----------|------------|--------|
| M1 | Automated Gates (CI) | **S–M** | — | ARF-02, ARF-06, OQ-3 (ADR-0003) |
| M2 | Event-Sourced Orchestrator Core | **M** | M1 | ARF-04, ARF-05, ARF-09, REV-8, OQ-11, OQ-17 |
| M3 | Framework/Instance Separation | **M** | M2 | ARF-03, REV-10, OQ-19 |
| M4 | Task Engine v1 | **L** | M2, M3 | ARF-07, OQ-12, OQ-13 |
| M5 | Worker Prompts & Eval Harness | **M** | M1 (evals); M4 (integration) | OQ-4, OQ-8, OQ-10, OQ-15 |
| M6 | Knowledge System v1 | **M** | M1 | REV-9, OQ-14 |
| M7 | Monitoring & Watchdog v1 | **M** | M2, M4 | OQ-18 |
| M8 | Governance Closeout | **S–M** | rolling | ARF-08, OQ-2, OQ-9, OQ-16 |

## 3. Milestone Records

### M1 — Automated Gates (CI)
- **Goal:** Every documented quality gate runs as a named CI check; `main` is protected by machinery.
- **Scope:** ARF-02, ARF-06; ADR-0003 (ratify GitHub platform, answering OQ-3).
- **Deliverables:** `scripts/check-links`, `scripts/validate-manifests`, `scripts/check-drift` (README↔manifest criteria); GitHub Actions workflow running all checks + orchestrator unit smoke; branch protection on `main`; ADR-0003.
- **Acceptance criteria:** (1) a PR with a broken link fails CI; (2) a manifest/README criteria mismatch fails CI; (3) an invalid `phase.json` fails CI; (4) direct push to `main` is rejected; (5) all checks green on the existing repo as-is.
- **Documentation:** CI section added to `orchestrator/README.md`; `scripts/README.md`; quality-standards gains the check-name mapping.
- **Rollback:** disable the workflow file (one revert); branch protection toggled off by admin. Nothing else depends on it yet.
- **Difficulty:** S–M — the checks already exist ad-hoc; the work is committing and wiring them.
- **Dependencies:** none.
- **Risks:** *False-positive drift checks on legacy phases* → run in report-only mode for one week before enforcing.

### M2 — Event-Sourced Orchestrator Core
- **Goal:** The orchestrator's truth becomes an append-only event log with actor, timestamp, and evidence; the snapshot demotes to cache.
- **Scope:** ARF-04 (evidenced checks), ARF-05 (audit trail), ARF-09 (module split), REV-8; storage ADR resolving OQ-11 + OQ-17.
- **Deliverables:** `state/`, `gates/`, `events/`, `cli/` module split; `check <id> --evidence <ref>` recording actor+timestamp; event log (JSONL) + replay; snapshot rebuilt from log; unit tests for gates and replay; the storage ADR.
- **Acceptance criteria:** (1) every state-changing command emits an event with actor/timestamp/cause; (2) deleting the snapshot and replaying reproduces identical state (golden test); (3) `check` without `--evidence` fails for self-review checks; (4) existing state migrates via a recorded migration event; (5) coverage ≥ 80% on the new modules.
- **Documentation:** orchestrator README rewrite; event taxonomy reference.
- **Rollback:** the pre-M2 CLI is tagged; revert restores it — the event log is additive, so no data loss either direction.
- **Difficulty:** M — mechanical but touches state migration (automatic M+ per estimation rules).
- **Dependencies:** M1 (tests must run in CI).
- **Risks:** *State migration corrupts history* → migration writes to a new log, old `.state.json` archived read-only; *evidence field becomes ceremony* → Quality Manager audits a sample in M7's first digest.

### M3 — Framework/Instance Separation
- **Goal:** One framework repo serves N project instances; ContentOS's own build becomes instance #0.
- **Scope:** ARF-03, REV-10; pinning ADR (OQ-19).
- **Deliverables:** instance template (`<project>-contentos`); `contentos init <project>`; `CONTENTOS_PROJECT_ROOT` resolution; instance-side `logs/`, `artifacts/`, state; the pinning ADR; migration of the current meta-instance.
- **Acceptance criteria:** (1) `init` creates a working instance whose `status` runs against its own state; (2) two instances operate side-by-side from one framework clone; (3) framework upgrade = pin bump PR in the instance, verified by a fixture; (4) ContentOS-as-instance-#0 passes the full golden-pipeline test.
- **Documentation:** "Using ContentOS on a project" guide (the missing front-door doc); README updates.
- **Rollback:** instances are new repos — deleting them reverts cleanly; the framework keeps working standalone until the meta-instance migrates (last step, own revert).
- **Difficulty:** M — path handling everywhere plus one migration.
- **Dependencies:** M2 (event log location must be settled first).
- **Risks:** *Dogfooding breaks the build's own history* → migrate instance #0 last, behind the fixture test; *path bugs* → integration test matrix (framework-relative vs instance-relative) in CI.

### M4 — Task Engine v1
- **Goal:** The Workflow Engine's task lifecycle runs for real: briefs, engagements, gates, and approvals as events.
- **Scope:** ARF-07 (execution contract in `phase.json`/briefs); lifecycle subset (all 13 states; fan-out/fan-in deferred to v2); heartbeat ADR (OQ-12); approval surface ADR (OQ-13).
- **Deliverables:** task/brief schema + commands (`task create/brief/start/deliver/review/approve`); scheduler (priority + WIP + SLA timers); typed-retry machinery; the two ADRs; golden-pipeline behavioral test.
- **Acceptance criteria:** (1) a fixture task walks brief→done emitting the designed event sequence; (2) transient failure auto-retries ×3 then escalates (test); (3) approval timeout emits escalation, never auto-approves (test); (4) cycles in `depends-on` are rejected at creation; (5) a parked task resumes by date.
- **Documentation:** engine user guide; execution-contract reference.
- **Rollback:** task engine is additive CLI surface over the event core — feature-flag off returns to phase-gate-only operation; events already written remain valid history.
- **Difficulty:** L — the largest coherent seam; scope-capped by deferring fan-out, cross-machine workers, and preemption to v2 triggers.
- **Dependencies:** M2, M3.
- **Risks:** *Scope creep toward the full engine* → v1 boundary written into the SPEC; *approval surface friction for the solo founder* → OQ-13 ADR prototypes CLI + GitHub review in parallel, picks by one week of real use (OQ-18 test rides along).

### M5 — Worker Prompts & Eval Harness
- **Goal:** The four workers exist as versioned, eval-gated prompt specs; prompt changes cannot ship on vibes.
- **Scope:** OQ-8 (harness ADR); four prompt specs from the Phase 4 designs; OQ-15 (context budget units ADR); OQ-4/OQ-10 (reviewer-identity ADR).
- **Deliverables:** `prompts/workers/` specs (prompt-template compliant); golden-task eval suites per worker (attribute-12 cases); CI job running evals on prompt changes; the three ADRs.
- **Acceptance criteria:** (1) each worker's eval suite runs green on its v1 prompt; (2) a deliberately degraded prompt fails its evals in CI (canary test); (3) the Reviewer spec refuses own-work engagements per the identity ADR's definition; (4) every prompt carries version + changelog.
- **Documentation:** prompt library registry updates; eval-writing guide.
- **Rollback:** prompts are versioned files — revert restores the prior version; evals are additive CI.
- **Difficulty:** M — evals for open-ended outputs need property-based criteria (the Phase 4 designs already state them as properties).
- **Dependencies:** M1 (CI); M4 for engine integration only — specs and evals land independently before it.
- **Risks:** *Eval flakiness on model nondeterminism* → property checks over exact-match; N-run majority for gate decisions; *harness lock-in* → ADR requires a runner-agnostic case format (JSON cases + expected properties).

### M6 — Knowledge System v1
- **Goal:** The Distilled tier operates: learnings register live, indices automated, linkage auditable.
- **Scope:** REV-9; register format ADR (OQ-14); index automation; linkage-audit script.
- **Deliverables:** `artifacts/learnings/` with the decided format; Curator write-path convention documented; index-freshness CI check (artifact present ⇒ indexed); `scripts/audit-links` (decision↔artifact↔event chains); the format ADR.
- **Acceptance criteria:** (1) an unindexed artifact fails CI; (2) a learning entry cites ≥ 1 source episode by reference (schema check); (3) the linkage audit runs and reports chain breaks on a seeded fixture; (4) the search routing table's "has X been tried?" path resolves against the register.
- **Documentation:** knowledge-system operating guide (Curator's §§5–13 duties made concrete).
- **Rollback:** additive directory + CI checks; disable the checks, keep the data.
- **Difficulty:** M — format decisions plus two scripts.
- **Dependencies:** M1; enriched by M2's events but not blocked by them.
- **Risks:** *Register becomes write-only noise* → the M7 digest surfaces register reads/uses, and the quarterly audit (knowledge design §11) has its first scheduled run in M8.

### M7 — Monitoring & Watchdog v1
- **Goal:** Nothing fails silently: stalls, SLA breaches, and gate anomalies reach the founder through one channel.
- **Scope:** OQ-18 (channel sufficiency test); event-derived metrics; weekly digest generation; stall/SLA alerting.
- **Deliverables:** `scripts/watchdog` (reads events, applies the engine §11 thresholds); GitHub-issue alerting + mobile notification path; digest generator (COO artifact); evidence-audit sample in digest (M2's follow-up).
- **Acceptance criteria:** (1) a fixture stall (queued > SLA) opens an alert issue; (2) an unacked critical alert escalates after 1h (test clock); (3) the weekly digest generates from real events with cycle-time, rework, and approval-latency metrics; (4) one month of channel use passes the OQ-18 sufficiency review (CDR if it fails).
- **Documentation:** monitoring runbook; digest reading guide.
- **Rollback:** watchdog is a reader — disabling it loses visibility, never data.
- **Difficulty:** M — thresholds and plumbing; the hard part (event data) exists by M2/M4.
- **Dependencies:** M2, M4.
- **Risks:** *Alert fatigue for one human* → severity budget (max N non-critical/week surfaced in digest, not as alerts), tuned in the first month.

### M8 — Governance Closeout
- **Goal:** The remaining governance debt is retired; the framework is ready to be judged autonomization-worthy.
- **Scope:** ARF-08 (LICENSE, CDR-0001); OQ-9 (above-worker agent specs — extend the Worker Contract upward or a dedicated phase, CTO proposal → CEO); OQ-16 (Quality Manager audits the Curator — decided with OQ-9); OQ-2 (CEO approval-SLA CDR after one operating month); DR runbook finalized + first drill; backup scripts (monthly bundle) live.
- **Deliverables:** LICENSE + CDR-0001; the OQ-9/OQ-16 decision (CDR or phase charter); OQ-2 CDR; `scripts/backup-mirror`; DR runbook + logged drill results.
- **Acceptance criteria:** (1) LICENSE present and CDR-recorded; (2) a full mirror-restore drill passes and is logged as events; (3) OQ-9/OQ-16/OQ-2 each closed by a recorded decision; (4) zero items remain unassigned in this roadmap's matrix.
- **Documentation:** DR runbook; governance updates per decision.
- **Rollback:** n/a for decisions (append-only); scripts are additive.
- **Difficulty:** S–M — mostly decisions and scripts; the drill is the real test.
- **Dependencies:** rolling — LICENSE/backup can land any time after M1; OQ-2 needs a month of operation (post-M4); the drill needs M1's scripts.
- **Risks:** *Closeout drifts forever* → M8 has a hard review date: one month after M7 ships, the CEO reviews anything still open.

## 4. Traceability Matrix

| Item | Status | Where |
|------|--------|-------|
| ARF-01 (no version control) | **Done** | Resolved 2026-07-11, commit `d2844d7` |
| ARF-02 (gates unenforced) | Assigned | M1 |
| ARF-03 (state couples framework) | Assigned | M3 |
| ARF-04 (self-attested checks) | Assigned | M2 |
| ARF-05 (no audit trail) | Assigned | M2 |
| ARF-06 (duplicated sources of truth) | Assigned | M1 (drift check) |
| ARF-07 (no execution abstraction) | Assigned | M4 |
| ARF-08 (no license) | Assigned | M8 |
| ARF-09 (orchestrator monolith) | Assigned | M2 |
| REV-8 (event sourcing) | Assigned | M2 |
| REV-9 (learnings register) | Assigned | M6 |
| REV-10 (repo separation) | Assigned | M3 |
| REV-1..7 | **Done** | Design-only revisions, absorbed in approved artifacts |
| OQ-1 (real business unknown) | Deferred | Parallel track: Phase -1 discovery (own gate); owner: CEO schedules |
| OQ-2 (CEO SLA sustainability) | Assigned | M8 (CDR after one operating month) |
| OQ-3 (platform choice) | Assigned | M1 (ADR-0003) |
| OQ-4 (reviewer independence) | Assigned | M5 (identity ADR) |
| OQ-5 (CMO/CFO cadence) | Deferred | Post-discovery CDR; owner: CEO; trigger: discovery approved |
| OQ-6 (financial delegation) | Deferred | Owner: CFO/CEO; trigger: 12 months clean closes |
| OQ-7 (consultant dual-context) | Deferred | Owner: COO; trigger: first real discovery engagement |
| OQ-8 (eval harness) | Assigned | M5 |
| OQ-9 (above-worker agent specs) | Assigned | M8 |
| OQ-10 (agent identity) | Assigned | M5 (same ADR as OQ-4) |
| OQ-11 (event log storage) | Assigned | M2 (storage ADR) |
| OQ-12 (heartbeats) | Assigned | M4 |
| OQ-13 (approval surface) | Assigned | M4 |
| OQ-14 (register format) | Assigned | M6 |
| OQ-15 (context budget units) | Assigned | M5 |
| OQ-16 (who audits the Curator) | Assigned | M8 |
| OQ-17 (commit events vs archive) | Assigned | M2 (same storage ADR) |
| OQ-18 (alert channel sufficiency) | Assigned | M7 |
| OQ-19 (pinning mechanics) | Assigned | M3 |

**33/33 accounted for: 24 assigned, 4 deferred with owner+trigger, 5 done.**

## 5. Parallel Tracks

- **Discovery (Phase -1) for the real business** — runs any time the stakeholder is
  ready; gated by its own phase gate, not a milestone. Its output re-validates ASM-1..4
  and OQ-5, and triggers the product roadmap (a second roadmap of product milestones,
  planned by this same phase when the time comes).

## 6. Risks (portfolio level)

| Risk | Mitigation |
|------|-----------|
| Solo-approver bandwidth: 8 milestones × gates through one human | Milestones sized for ≤ 48h review windows; M8's OQ-2 CDR re-tunes SLAs with real data |
| Dogfooding hazard: the framework migrates itself twice (M2 state, M3 instance #0) | Migration last-step-with-fixture pattern in both; old state archived read-only |
| Eval quality ceiling: bad evals rubber-stamp bad prompts | Canary acceptance criterion in M5 (a degraded prompt *must* fail); QM audits samples via M7 digest |
| Plan staleness: designs meet reality at M4 | Structural escalations from engagements feed SPEC amendments per Worker Contract — the plan bends on the record, not silently |

## 7. Open Questions

None new. Every open question from phases 1–7 is in §4; questions arising during
implementation follow the engine's escalation paths into ADRs/CDRs.

---

### Sign-off
- **Planner:** Chief Software Architect (CTO) · 2026-07-11
- **Approved by:** Stakeholder (Liliana) · 2026-07-11

> Approval of this roadmap authorizes the **Implement rung**: each milestone becomes
> SPECs and engagements under the Workflow Engine's rules, in the order planned here.
