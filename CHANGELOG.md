# Changelog

All notable changes to ContentOS are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com), and the project adheres to
[Semantic Versioning](https://semver.org). See the
[changelog strategy](docs/foundation/changelog-strategy.md) for the rules.

## [Unreleased]

_Nothing yet._

## [0.1.0] — 2026-07-14

The first release: the complete framework — design cycle (phases -1..10), all eight
implementation milestones (M1–M8), and plug-and-play distribution.

### Added
- Engineering Handbook (`docs/`) establishing the 20 foundational standards, strategies,
  and processes for the repository.
- Reusable document templates: ADR, CDR, SPEC, prompt, and README.
- Append-only decision log with ADR and CDR indices; seed decision
  [ADR-0001](docs/decisions/adr/0001-documentation-first-foundation.md) recording the
  documentation-first foundation.
- Root `CONTRIBUTING.md` guide.
- Phase -1 (Strategic Discovery) module and the orchestrator pipeline with phase gating.
- Governing prompts (`prompts/`): the **Master Prompt** (Chief Software Architect role)
  loaded across all design/build phases, and the **Self-Review** gate run after phases 1–8.
- Orchestrator enforcement of the Self-Review: phases with `self_review: true` must satisfy
  every self-review check (defined once in `pipeline.json`) in addition to their own exit
  criteria before advancing.
- Self-Review gate v2.0.0: aligned with the canonical 16-lens Chief Architect prompt
  (critical evaluation, challenge assumptions, propose better designs, update docs,
  production-quality bar), replacing the synthesized priorities-based checklist.
- Phase 1 (Architecture Review) module — the first build phase under the Self-Review
  gate — registered in the pipeline after Strategic Discovery.
- First Architecture Review Report
  ([artifacts/](artifacts/architecture-review-report-2026-07-11.md)): nine findings
  (ARF-01…09), severity-ranked, with a recommended remediation sequence. **Approved by the
  stakeholder 2026-07-11.**
- Phase 2 (Organization Design) module registered in the pipeline after Architecture
  Review.
- Organization Design Document
  ([artifacts/](artifacts/organization-design-2026-07-11.md)): 13 roles across the six
  layers (Executive, Management, Worker, Infrastructure, Knowledge, Automation), each with
  the nine attributes, plus decision-rights matrix, escalation map, and autonomization
  trajectory. **Approved by the stakeholder 2026-07-11.**
- Phase 3 (Executive & Management Layer) module registered in the pipeline.
- Executive & Management Design
  ([artifacts/](artifacts/executive-management-design-2026-07-11.md)): the five-seat
  C-suite (CEO human, CTO/COO/CMO AI, CFO hybrid), 11 attributes each, as formal
  revisions REV-1..5 of the approved organization; department map, updated decision
  rights, budget ownership.
- Current-of-record artifact index in `artifacts/README.md` (Self-Review finding SR3-1).
- Remote established: private GitHub repository `LPintos14/ContentOS`.
- Executive & Management Design **approved by the stakeholder 2026-07-11**.
- Phase 4 (Worker System) module registered in the pipeline.
- Worker System Design ([artifacts/](artifacts/worker-system-design-2026-07-11.md)): the
  Worker Contract (stateless, engagement-scoped, idempotent, failure-typed, uniformly
  logged) and four agent-grade worker specs (12 attributes each), plus three
  declared-future workers with staffing triggers (REV-6) and the Technical Writer
  re-scoped to engagement form (REV-7). **Approved by the stakeholder 2026-07-11.**
- Phase 5 (Workflow Engine) module registered in the pipeline.
- Workflow Engine Design ([artifacts/](artifacts/workflow-engine-design-2026-07-11.md)):
  13-state task lifecycle, event-sourced system of record (REV-8, resolving ARF-05 at
  design level), typed retries with idempotency end-to-end, approval routing derived from
  the decision-rights matrix, replay-based recovery, conflict prevention by construction,
  and a closed list of eight human intervention points; includes the three required
  decision trees. **Approved by the stakeholder 2026-07-11.**
- Phase 6 (Knowledge System) module registered in the pipeline.
- Knowledge System Design
  ([artifacts/](artifacts/knowledge-system-design-2026-07-11.md)): four-tier model
  (Canonical, Operational, Episodic, Distilled) with a 13-type taxonomy (one home, one
  owner each), Curator-mediated shared writes, bounded context assembly with freshness
  rules, question-routed search with a declared escalation trigger, the closed learning
  loop feeding autonomization trust gates, and the learnings register (REV-9).
  **Approved by the stakeholder 2026-07-11.**
- Phase 7 (Infrastructure) module registered in the pipeline.
- Infrastructure Design
  ([artifacts/](artifacts/infrastructure-design-2026-07-11.md)): git-native,
  single-platform (GitHub, pending ADR-0003) infrastructure — nine components designed
  now, six deferred with numeric triggers; framework/instance separation at the repo
  boundary (REV-10, resolving ARF-03 at design level); CI check table enforcing every
  documented quality gate (ARF-02 design); RPO ≤ one push / RTO ≤ 1 h disaster recovery
  with quarterly tests; the consolidated scalability trigger table as standing growth plan.
  **Approved by the stakeholder 2026-07-11.**
- Phase 8 (Roadmap) module registered in the pipeline — the design cycle's final phase
  (Document rung).
- Implementation Roadmap
  ([artifacts/](artifacts/implementation-roadmap-2026-07-11.md)): eight independently
  deployable milestones (M1 automated gates → M8 governance closeout) with per-milestone
  acceptance criteria, rollback procedures, difficulty, dependency DAG, and risks; full
  traceability closeout — 38/38 accumulated items assigned, deferred with owner+trigger,
  or done. **Approved by the stakeholder 2026-07-11.**
- Phase 9 (Final Audit) module registered in the pipeline — the last gate before the
  Implement rung.
- Final Audit Report ([artifacts/](artifacts/final-audit-report-2026-07-11.md)):
  11 areas audited with mechanical evidence; 8 findings (FA-01..08), all with resolution
  classes; two recorded accepted exceptions with owners and expiries (unprotected `main`
  until M1; local-only phase state until M2); five documentation defects fixed in-phase.
  **Verdict: PASS WITH CONDITIONS — implementation must begin with M1.**

- Third governing prompt: the **Final Enterprise Review**
  ([prompts/final-review.md](prompts/final-review.md)) — run once between the design
  cycle and implementation, at seven enterprise-scale assumptions; registered as
  Phase 10 (Enterprise Readiness Review) in the pipeline.
- Enterprise Architecture Review
  ([artifacts/](artifacts/enterprise-architecture-review-2026-07-11.md)): nine findings
  (ER-01..09), zero redesign-class; four recommendation amendments (REV-11a–d: event-store
  interface in M2, published manifest schema in M1, widened identity + eval tiering in M5,
  three new growth triggers); **verdict: production-level architecture reached** — the
  Implement rung's five load-bearing abstractions named.

- **Milestone M1 — Automated Gates** ([SPEC-0001](specs/SPEC-0001-automated-gates.md)):
  committed check battery (`scripts/`: links, manifest contract, criteria drift,
  secrets), the published `phase.json` JSON Schema as the plugin contract
  (REV-11b), orchestrator unit + end-to-end + canary test suite (`tests/`), GitHub
  Actions CI on every push/PR, and [ADR-0003](docs/decisions/adr/0003-github-as-consolidated-platform.md)
  ratifying GitHub as the consolidated platform (closes OQ-3; ARF-02 and ARF-06 now
  machine-enforced).

- **Milestone M2 — Event-Sourced Orchestrator Core**
  ([SPEC-0002](specs/SPEC-0002-event-sourced-core.md),
  [ADR-0004](docs/decisions/adr/0004-event-log-storage-and-interface.md)): the
  orchestrator's truth is now an append-only event log (`logs/events/`, committed —
  resolves FA-08) behind the published `EventStore` interface (REV-11a); every command
  records actor, timestamp, and cause; self-review checks require `--evidence` (ARF-04);
  state is replay-derived with the snapshot demoted to cache (REV-8, ARF-05); module
  split `gates`/`core`/`eventstore`/CLI (ARF-09); legacy state auto-migrates as a single
  recorded event.

- **Milestone M3 — Framework/Instance Separation**
  ([SPEC-0003](specs/SPEC-0003-instance-separation.md),
  [ADR-0005](docs/decisions/adr/0005-instance-pinning-by-declared-version.md)): one
  framework checkout now serves N project instances — `contentos.py init` creates an
  instance (manifest, event log, artifacts, git repo), `CONTENTOS_PROJECT_ROOT` selects
  it, and instances pin a framework version with advisory mismatch warnings (closes
  ARF-03 and OQ-19; implements REV-10). This repo is declared instance #0
  (`contentos.json`). New guide:
  [Using ContentOS on a project](docs/guides/using-contentos-on-a-project.md).

- **Milestone M4 — Task Engine v1**
  ([SPEC-0004](specs/SPEC-0004-task-engine-v1.md)): the Workflow Engine's 13-state task
  lifecycle runs for real on a dedicated event stream — briefs as the execution contract
  (ARF-07), typed retries (transient ×3, rework ×2) with escalate-on-exhaustion,
  approval timeouts that escalate and never auto-approve, dependency DAG with cycle
  rejection at create, park/auto-resume by date, WIP 1-per-worker, and STALE detection.
  Two decisions recorded:
  [ADR-0006](docs/decisions/adr/0006-heartbeat-by-event-recency.md) (liveness by event
  recency, detection-on-read — closes OQ-12) and
  [ADR-0007](docs/decisions/adr/0007-cli-as-approval-surface.md) (the CLI as the
  approval surface — closes OQ-13). New guide:
  [Task Engine](docs/guides/task-engine.md).

- **Milestone M5 — Worker Prompts & Eval Harness**
  ([SPEC-0005](specs/SPEC-0005-worker-prompts-evals.md)): the four workers exist as
  versioned prompt specs (`prompts/workers/`) derived from the approved Phase 4 designs,
  eval-gated by a two-tier harness
  ([ADR-0008](docs/decisions/adr/0008-two-tier-eval-harness.md), closes OQ-8) —
  structural invariants in CI on every change, behavioral golden tasks via any
  `CONTENTOS_MODEL_CMD` runner with property expectations and explicit SKIPPED
  reporting. Agent identity and the own-work refusal defined in
  [ADR-0009](docs/decisions/adr/0009-agent-identity-and-own-work.md) (closes OQ-4/OQ-10,
  REV-11c); context budgets in items+bytes in
  [ADR-0010](docs/decisions/adr/0010-context-budget-in-items-and-bytes.md) (closes
  OQ-15). New guide: [Writing Prompt Evals](docs/guides/prompt-evals.md).

- **Milestone M6 — Knowledge System v1**
  ([SPEC-0006](specs/SPEC-0006-knowledge-v1.md),
  [ADR-0011](docs/decisions/adr/0011-learnings-one-file-per-entry.md)): the Distilled
  tier operates — the learnings register (`artifacts/learnings/`, one cited file per
  entry, closes OQ-14/REV-9) opens seeded with three real implement-rung learnings;
  two new battery checks in CI: `check_index` (unindexed artifacts and unsourced
  learnings fail) and `audit_links` (the decision↔artifact navigation contract — which
  found and resolved three real chain gaps on arrival). New guide:
  [Knowledge Operations](docs/guides/knowledge-operations.md).

- **Milestone M7 — Monitoring & Watchdog v1**
  ([SPEC-0007](specs/SPEC-0007-watchdog-v1.md)): `scripts/watchdog.py` — `scan` applies
  the engine's thresholds (task stalls, stale running tasks, approval-overdue as
  critical, phase gates waiting on approval) with deduplicated alerts through the
  configurable `CONTENTOS_ALERT_CMD` channel (stdout fallback, never silent) and
  one-time escalation of unacked criticals after 1 h; `ack` records acknowledgment as
  an event; `digest` generates the COO's weekly artifact (cycle time, approval latency,
  rework/retry rates, escalations, register activity, and the ARF-04 evidence-audit
  sample) to `artifacts/digests/` — first real digest committed. New guide:
  [Monitoring Runbook](docs/guides/monitoring-runbook.md); OQ-18's one-month channel
  review scheduled for M8.

- **Milestone M8 — Governance Closeout**
  ([SPEC-0008](specs/SPEC-0008-governance-closeout.md)): the roadmap's final milestone.
  [LICENSE](LICENSE) (source-available, all rights reserved) with the company's first
  three CDRs — [CDR-0001](docs/decisions/cdr/0001-public-source-available-posture.md)
  (public visibility posture, closes ARF-08/FA-05),
  [CDR-0002](docs/decisions/cdr/0002-management-agent-specs-on-demand.md) (OQ-9:
  management agent specs on staffing demand by the worker pattern),
  [CDR-0003](docs/decisions/cdr/0003-quality-manager-audits-the-curator.md) (OQ-16: QM
  audits the Curator annually). `scripts/backup_mirror.py` (dated bundle + automatic
  restore verification) with the **first DR drill executed and verified**, logged as an
  event; [DR runbook](docs/guides/disaster-recovery-runbook.md). OQ-2 and OQ-18 reviews
  registered as parked engine tasks (resume 2026-08-14). On merge: repository goes
  public, `main` gains branch protection (M1 AC-4 completed; FA-01 exception retired).

- **Distribution — plug-and-play packaging**
  ([ADR-0012](docs/decisions/adr/0012-distribution-installer-and-claude-skill.md)):
  `install.sh` (framework to `~/.contentos`, `contentos` command on PATH, automatic
  skill install, safe re-run upgrades) and the **Claude Code skill**
  ([skill/contentos/SKILL.md](skill/contentos/SKILL.md)) that teaches any agent to
  operate the whole system — roles, phase loop, gates, evidence, task engine, and the
  approval discipline. The CLI now auto-detects the instance from the working directory
  (nearest `contentos.json`; env var still wins), so `cd my-project && contentos status`
  just works. README gains the three-command Quick Start. pip packaging deferred with a
  trigger; template-repo distribution rejected (drift).

### Changed
- Self-Review gate v2.0.1: scope wording generalized from "phases 1–8" to all build
  phases (five living documents updated; audit finding FA-03).

---

> Releases will appear below this line once the first version is tagged. See the
> [release strategy](docs/foundation/release-strategy.md).
