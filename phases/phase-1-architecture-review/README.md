# Phase 1 — Architecture Review

**Rung:** Design · **Produces:** `Architecture Review Report` · **Self-Review:** required

The first build phase. The Principal Software Architect reviews the **complete project as
it exists today** — structure, decisions, processes, tooling, and any code — and produces
a severity-ranked report of weaknesses. Nothing is fixed in this phase; it is diagnosis,
not surgery.

> Do not generate production code. Produce only an Architecture Review Report.

---

## The Documents

| File | Role |
|------|------|
| [`SYSTEM-PROMPT.md`](SYSTEM-PROMPT.md) | The reviewer role, layered on the [master prompt](../../prompts/master-prompt.md). |
| [`REVIEW-CHECKLIST.md`](REVIEW-CHECKLIST.md) | The nine review lenses, with probing questions per lens. |
| [`REPORT-TEMPLATE.md`](REPORT-TEMPLATE.md) | The Architecture Review Report format. |
| [`phase.json`](phase.json) | Manifest — this phase opts into the [Self-Review gate](../../prompts/self-review.md). |

## How to Run This Phase

1. **Load the roles.** The [master prompt](../../prompts/master-prompt.md) is already in
   force; layer `SYSTEM-PROMPT.md` on top.
2. **Survey everything.** Read the whole repository: documents, decisions, manifests,
   tooling, artifacts, and code if any exists. Nothing is out of scope.
3. **Apply the nine lenses** from `REVIEW-CHECKLIST.md`, one at a time. A lens with zero
   findings requires a justification, not a shrug.
4. **Rank and report.** Write the report from `REPORT-TEMPLATE.md`, findings ordered by
   severity, each with an actionable recommendation.
5. **Run the [Self-Review](../../prompts/self-review.md)**, satisfy the gate, get approval.

## Exit Criteria

- [ ] All nine lenses were applied to the entire project.
- [ ] Every finding has a severity and an actionable recommendation.
- [ ] Findings are honest — including ones that implicate earlier decisions.
- [ ] No production code was generated.
- [ ] The Architecture Review Report exists in `artifacts/` and is approved.

## What This Phase Must Not Do

- ❌ Fix anything. Findings become SPECs, ADRs, or issues — not inline patches.
- ❌ Generate production code.
- ❌ Soften findings to protect prior work. The review is only useful if it is honest.
