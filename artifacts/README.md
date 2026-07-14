# artifacts

**Purpose:** generated phase deliverables — the reports and documents each methodology
phase produces (e.g. the Strategic Discovery Report, the Architecture Review Report).

## Conventions

- Files are named `<artifact>-<YYYY-MM-DD>.md` when dated, per the producing phase's
  `phase.json` (`produces.output`).
- Artifacts are **outputs**, not sources: authored standards live in `docs/`, phase
  definitions in `phases/`. See
  [folder-conventions.md](../docs/foundation/folder-conventions.md).
- An artifact's approval status lives in its own sign-off section.

## Index (current of record)

| Artifact | Phase | Status | Superseded by |
|----------|-------|--------|---------------|
| [Architecture Review Report](architecture-review-report-2026-07-11.md) | 1 | Approved | — |
| [Organization Design](organization-design-2026-07-11.md) | 2 | Approved | Executive sections → Executive & Management Design |
| [Self-Review Record — Phase 2](self-review-phase-2-2026-07-11.md) | 2 (gate) | Final | — |
| [Executive & Management Design](executive-management-design-2026-07-11.md) | 3 | Approved | — |
| [Worker System Design](worker-system-design-2026-07-11.md) | 4 | Approved | — |
| [Self-Review Record — Phase 4](self-review-phase-4-2026-07-11.md) | 4 (gate) | Final | — |
| [Workflow Engine Design](workflow-engine-design-2026-07-11.md) | 5 | Approved | — |
| [Self-Review Record — Phase 5](self-review-phase-5-2026-07-11.md) | 5 (gate) | Final | — |
| [Knowledge System Design](knowledge-system-design-2026-07-11.md) | 6 | Approved | — |
| [Self-Review Record — Phase 6](self-review-phase-6-2026-07-11.md) | 6 (gate) | Final | — |
| [Infrastructure Design](infrastructure-design-2026-07-11.md) | 7 | Approved | — |
| [Self-Review Record — Phase 7](self-review-phase-7-2026-07-11.md) | 7 (gate) | Final | — |
| [Implementation Roadmap](implementation-roadmap-2026-07-11.md) | 8 | Approved | — |
| [Self-Review Record — Phase 8](self-review-phase-8-2026-07-11.md) | 8 (gate) | Final | — |
| [Final Audit Report](final-audit-report-2026-07-11.md) | 9 | Approved | — |
| [Self-Review Record — Phase 9](self-review-phase-9-2026-07-11.md) | 9 (gate) | Final | — |
| [Enterprise Architecture Review](enterprise-architecture-review-2026-07-11.md) | 10 | Draft | Amends roadmap/infra scopes via REV-11a–d |
| [Self-Review Record — Phase 10](self-review-phase-10-2026-07-11.md) | 10 (gate) | Final | — |
| [Self-Review Record — Phase 3](self-review-phase-3-2026-07-11.md) | 3 (gate) | Final | — |

Maintained by the Knowledge Curator role; updated in the same change as any new or
superseded artifact — enforced by `scripts/check_index.py` in CI.

The Distilled tier lives in [`learnings/`](learnings/README.md) (REV-9, ADR-0011) with
its own index.
