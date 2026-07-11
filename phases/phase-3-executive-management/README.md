# Phase 3 — Executive & Management Layer

**Rung:** Design · **Produces:** `Executive & Management Design` · **Self-Review:** required

Zoom into the top of the [approved Organization Design](../phase-2-organization-design/):
design the complete C-suite — **CEO, CTO, COO, CMO, CFO** — with executive-grade depth
(11 attributes per role, including budget ownership and failure handling). This phase
**revises** the Phase 2 Executive layer from 2 roles to a full executive team and
re-wires Management underneath it, explicitly and on the record.

> Do not implement anything. Design only.

---

## The Documents

| File | Role |
|------|------|
| [`SYSTEM-PROMPT.md`](SYSTEM-PROMPT.md) | The executive-designer role, layered on the [master prompt](../../prompts/master-prompt.md). |
| [`DESIGN-GUIDE.md`](DESIGN-GUIDE.md) | The 11 executive attributes and the reconciliation rules against Phase 2. |
| [`REPORT-TEMPLATE.md`](REPORT-TEMPLATE.md) | The Executive & Management Design format. |
| [`phase.json`](phase.json) | Manifest — opts into the [Self-Review gate](../../prompts/self-review.md). |

## How to Run This Phase

1. **Load the roles.** Master prompt in force; layer `SYSTEM-PROMPT.md` on top.
2. **Start from the approved org.** The Phase 2 Organization Design is the base document;
   this phase produces its first formal revision, never a silent fork.
3. **Design the five executives**, each with all 11 attributes from `DESIGN-GUIDE.md`.
4. **Reconcile.** Map every Phase 2 role to its new owner; update decision rights and
   escalation lines that change; state every change as an explicit revision.
5. **Run the [Self-Review](../../prompts/self-review.md)** loop until production quality,
   then seek approval.

## Exit Criteria

- [ ] All five executives (CEO, CTO, COO, CMO, CFO) are fully specified.
- [ ] Every executive defines all 11 attributes — no placeholders.
- [ ] The design reconciles explicitly with the approved Phase 2 organization (role
      mapping, no orphan roles).
- [ ] Decision authority is consistent with the decision-rights matrix; every change is a
      declared revision.
- [ ] Every executive has failure handling, including an override/replacement path.
- [ ] Nothing was implemented — the deliverable is design only.
- [ ] The Executive & Management Design exists in `artifacts/` and is approved.

## What This Phase Must Not Do

- ❌ Implement anything.
- ❌ Contradict the approved Phase 2 design silently — every divergence is a named revision.
- ❌ Create executives without departments to own or deliverables to produce.
