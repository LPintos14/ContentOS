# Architecture Review Report

> The deliverable of Phase 1. Findings only — no fixes, no production code. Copy to
> `artifacts/architecture-review-report-<YYYY-MM-DD>.md`.

**Project:** `<name>`
**Reviewer:** Principal Software Architect
**Date:** `<YYYY-MM-DD>`
**Scope:** `<what was reviewed — should be "the complete project">`
**Status:** `Draft | Under Review | Approved`

---

## 1. Executive Summary

The state of the architecture in three to five paragraphs: overall health, the dominant
risks, and the top findings a decision-maker must know. Include a one-line verdict.

## 2. Review Scope & Method

What was examined, which lenses were applied, and any areas that could not be assessed
(and why). Unassessed areas are declared, never silently skipped.

## 3. Findings

Ordered by severity, most severe first. Every finding uses this shape:

### ARF-NN — `<title>` `[Severity: Critical | High | Medium | Low]`
- **Lens:** `<which of the nine>`
- **Evidence:** where this was observed (paths, docs, behaviors).
- **Impact:** what it costs us if unaddressed — concretely.
- **Recommendation:** the actionable next step, and its vehicle
  (`SPEC-…`, `ADR-…`, `CDR-…`, or task).

## 4. Findings Summary

| ID | Title | Lens | Severity | Recommended vehicle |
|----|-------|------|----------|--------------------|

## 5. Clean Lenses

Lenses that produced no findings, each with the justification for why the project is
genuinely clean there.

## 6. Systemic Observations

Patterns that cut across findings — root causes rather than symptoms.

## 7. Recommended Sequence

The order in which findings should be addressed and why (dependencies, risk, cost).

---

### Sign-off
- **Reviewer:** Principal Software Architect · `<date>`
- **Approved by:** `<stakeholder>` · `<date>`

> Approval sends the findings into the pipeline as SPECs/ADRs/CDRs. This report changes
> nothing by itself — it exists to make the next changes deliberate.
