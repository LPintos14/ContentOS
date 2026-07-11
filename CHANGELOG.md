# Changelog

All notable changes to ContentOS are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com), and the project adheres to
[Semantic Versioning](https://semver.org). See the
[changelog strategy](docs/foundation/changelog-strategy.md) for the rules.

## [Unreleased]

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
  trajectory.

---

> Releases will appear below this line once the first version is tagged. See the
> [release strategy](docs/foundation/release-strategy.md).
