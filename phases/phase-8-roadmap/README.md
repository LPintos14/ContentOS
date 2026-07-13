# Phase 8 — Roadmap

**Rung:** Document · **Produces:** `Implementation Roadmap` · **Self-Review:** required

The last phase of the design cycle. Split everything the approved designs demand into
**implementation milestones** — each independently deployable, independently testable,
documented, rollback-able, and acceptance-gated — with difficulty, dependencies, order,
and risks estimated. The roadmap is also the **traceability closeout**: every open
finding (ARF), revision (REV), and open question (OQ) accumulated across phases 1–7 maps
to a milestone or is deferred with an owner and a date-or-trigger.

> Plan only. The milestones are defined here; they are built in the Implement rung.

---

## The Documents

| File | Role |
|------|------|
| [`SYSTEM-PROMPT.md`](SYSTEM-PROMPT.md) | The roadmap-architect role, layered on the [master prompt](../../prompts/master-prompt.md). |
| [`DESIGN-GUIDE.md`](DESIGN-GUIDE.md) | Milestone discipline, estimation rules, and the traceability requirement. |
| [`REPORT-TEMPLATE.md`](REPORT-TEMPLATE.md) | The Implementation Roadmap format. |
| [`phase.json`](phase.json) | Manifest — opts into the [Self-Review gate](../../prompts/self-review.md). |

## How to Run This Phase

1. **Load the roles.** Master prompt in force; layer `SYSTEM-PROMPT.md` on top.
2. **Inventory the debt.** Collect every open ARF, REV implementation ticket, and OQ from
   the approved artifacts — this is the roadmap's raw material; nothing gets lost.
3. **Cut milestones along deployment seams**, not themes: each milestone must land on
   `main` alone, leave the system working, and be revertible alone.
4. **Estimate honestly:** difficulty, dependencies (a DAG — no cycles), order
   (topological), and named risks with mitigations.
5. **Close the traceability matrix** — every open item → milestone | deferred (owner +
   trigger).
6. **Run the [Self-Review](../../prompts/self-review.md)** loop until production quality,
   then seek approval.

## Exit Criteria

- [ ] Milestones cover everything the approved designs require for the Implement rung.
- [ ] Every milestone is independently deployable and independently testable.
- [ ] Every milestone includes documentation scope, rollback procedure, and acceptance
      criteria.
- [ ] Every milestone estimates difficulty, dependencies, and risks; order is topological.
- [ ] The traceability matrix maps every open ARF/REV/OQ to a milestone or an explicit
      deferral with owner and trigger.
- [ ] Nothing was implemented — the deliverable is a plan.
- [ ] The Implementation Roadmap exists in `artifacts/` and is approved.

## What This Phase Must Not Do

- ❌ Implement anything.
- ❌ Cut milestones by theme ("all the docs", "all the tests") — deployment seams only.
- ❌ Let any accumulated finding or question fall off the table silently.
