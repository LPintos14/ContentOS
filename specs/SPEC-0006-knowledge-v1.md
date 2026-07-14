# SPEC-0006: Knowledge System v1 (Milestone M6)

| Field | Value |
|-------|-------|
| **Status** | Approved |
| **Revision** | 1 |
| **Owner** | CTO |
| **Date** | 2026-07-14 |
| **Related** | Roadmap M6 (approved), [Knowledge System Design](../artifacts/knowledge-system-design-2026-07-11.md), REV-9, OQ-14 ([ADR-0011](../docs/decisions/adr/0011-learnings-one-file-per-entry.md)) |

> Approval basis: the stakeholder-approved roadmap defines M6's charter; the approved
> Knowledge System Design (§§5–13) defines the semantics this SPEC mechanizes.

## 1. Summary

The Distilled tier goes live: the **learnings register** (`artifacts/learnings/`, one
file per entry per ADR-0011) opens with real learnings from the implement rung; two new
checks join the battery — **index freshness** (an unindexed artifact or malformed
learning fails CI) and the **linkage audit** (decision↔artifact reference chains);
the Curator's operating duties become a concrete guide.

## 2. Requirements

- **FR-1** `artifacts/learnings/` per ADR-0011: one markdown file per entry
  (`LRN-NNNN-<slug>.md`) with required fields — ID, Type (learning | post-mortem |
  pattern), Date, Status, **Sources (≥ 1 reference)**, Tags — plus Learning / Why /
  How-to-apply body; an index README with the query-routing entry ("has X been tried?").
- **FR-2** `scripts/check_index.py`: every `artifacts/*.md` (except README) is linked
  from the artifact index; every learning file is linked from the learnings index and
  satisfies the schema (FR-1). Joins the battery and CI.
- **FR-3** `scripts/audit_links.py`: the navigation contract (knowledge design §6) —
  every ADR's Related row is non-empty; every design artifact names its base documents;
  every learning's file-path sources resolve. Joins the battery and CI.
- **FR-4** The register opens **seeded with the implement rung's real learnings** —
  the register must never be born empty inventory.
- **FR-5** Curator operating guide: write paths (workers propose, Curator places),
  distillation cadence, pruning-with-events, and the concrete query routing table.
- **NFR-1** Zero dependencies; checks read-only.

## 3. Acceptance criteria

- [ ] AC-1 An artifact present but unindexed fails CI (fixture test).
- [ ] AC-2 A learning without a source reference fails CI (fixture test).
- [ ] AC-3 The linkage audit reports a seeded chain break (fixture test) and passes on
      the real repository.
- [ ] AC-4 "Has X been tried?" resolves against the register: a query over the index
      finds a seeded learning by tag/title (test), and the real register answers it for
      the seeded real learnings.
- [ ] AC-5 Prior suite green; battery clean.

## 4. Rollback & migration

- **Rollback:** revert the PR — the register directory and checks are additive; data
  written remains valid markdown.
- **Migration:** none.

## 5. Rollout & metrics

Single PR → CI green → stakeholder approval → merge. Success metric: the M7 digest can
report register reads/writes; the write-only-noise risk has its detector.
