# Phase 7 — Infrastructure

**Rung:** Design · **Produces:** `Infrastructure Design` · **Self-Review:** required

Design the **complete infrastructure** the company runs on — 15 components from
repositories to disaster recovery. The governing stance is **boring infrastructure with
measured triggers**: the smallest platform that honestly serves today (ASM-3: minimal
budget), where every deferred component carries a numeric trigger that activates its
ADR — never "we'll add it someday."

> Design only. Nothing is provisioned, installed, or configured in this phase.

---

## The Documents

| File | Role |
|------|------|
| [`SYSTEM-PROMPT.md`](SYSTEM-PROMPT.md) | The infrastructure-architect role, layered on the [master prompt](../../prompts/master-prompt.md). |
| [`DESIGN-GUIDE.md`](DESIGN-GUIDE.md) | The 15 components, the boring-first stance, and the trigger discipline. |
| [`REPORT-TEMPLATE.md`](REPORT-TEMPLATE.md) | The Infrastructure Design format. |
| [`phase.json`](phase.json) | Manifest — opts into the [Self-Review gate](../../prompts/self-review.md). |

## How to Run This Phase

1. **Load the roles.** Master prompt in force; layer `SYSTEM-PROMPT.md` on top.
2. **Absorb the foundation.** Repository structure, configuration, secrets policy,
   branching, and releases are already law — integrate by reference, extend by design.
3. **Serve the approved designs.** The engine's event log, the knowledge tiers, and the
   Worker Contract are the workloads this infrastructure must carry.
4. **Cover all 15 components**, each either designed-now or deferred-with-trigger.
5. **Design failure first where it counts:** backup, disaster recovery, and the RPO/RTO
   targets are commitments, not aspirations.
6. **Run the [Self-Review](../../prompts/self-review.md)** loop until production quality,
   then seek approval.

## Exit Criteria

- [ ] All 15 components are designed (repositories through scalability strategy).
- [ ] Foundation documents are absorbed by reference — nothing re-legislated.
- [ ] Every deferred component has a measurable activation trigger and its decision vehicle.
- [ ] Disaster recovery defines RPO/RTO targets, a runbook outline, and a test cadence.
- [ ] The design serves the approved workloads (event log, knowledge tiers, CI-enforced
      gates) — consistency confirmed, divergences declared.
- [ ] Nothing was implemented — the deliverable is design only.
- [ ] The Infrastructure Design exists in `artifacts/` and is approved.

## What This Phase Must Not Do

- ❌ Provision, install, or configure anything.
- ❌ Choose exciting technology without a workload that demands it.
- ❌ Defer anything without a numeric trigger — "later" without a threshold is "never"
      with better manners.
