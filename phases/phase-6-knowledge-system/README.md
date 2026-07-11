# Phase 6 — Knowledge System

**Rung:** Design · **Produces:** `Knowledge System Design` · **Self-Review:** required

Design the **organizational knowledge system** — the company's brain. Much of its raw
material already exists (the handbook, decision logs, templates, prompts, artifact index);
this phase unifies it into one designed system and adds what no earlier phase owned:
**memory tiers, context management, search, and the learning loop** that makes the company
smarter with every engagement.

> Design only. The knowledge system is described, not built.

---

## The Documents

| File | Role |
|------|------|
| [`SYSTEM-PROMPT.md`](SYSTEM-PROMPT.md) | The knowledge-architect role, layered on the [master prompt](../../prompts/master-prompt.md). |
| [`DESIGN-GUIDE.md`](DESIGN-GUIDE.md) | The 11 components, the tier model, and the single-source-of-truth discipline. |
| [`REPORT-TEMPLATE.md`](REPORT-TEMPLATE.md) | The Knowledge System Design format. |
| [`phase.json`](phase.json) | Manifest — opts into the [Self-Review gate](../../prompts/self-review.md). |

## How to Run This Phase

1. **Load the roles.** Master prompt in force; layer `SYSTEM-PROMPT.md` on top.
2. **Inventory before inventing.** Map what already exists (foundation docs, decisions,
   templates, prompts, artifacts, event log) — the design absorbs it, never duplicates it.
3. **Design the tier model first** — every component slots into a tier with one home and
   one owner.
4. **Cover all 11 components** from `DESIGN-GUIDE.md`.
5. **Close the learning loop** — knowledge that only accumulates is storage; knowledge
   that changes future behavior is a system.
6. **Run the [Self-Review](../../prompts/self-review.md)** loop until production quality,
   then seek approval.

## Exit Criteria

- [ ] All 11 components are designed (knowledge base through learning strategy).
- [ ] Every knowledge type has exactly one authoritative home and one owning role.
- [ ] Memory tiers are defined with write paths, consistent with stateless workers.
- [ ] Context management is bounded and explicit — what each agent loads, and why.
- [ ] The learning loop is closed: observe → distill → update → operate, with owners.
- [ ] Nothing was implemented — the deliverable is design only.
- [ ] The Knowledge System Design exists in `artifacts/` and is approved.

## What This Phase Must Not Do

- ❌ Build anything — no indices generated, no tooling, no stores provisioned.
- ❌ Duplicate what the foundation already governs — absorb by reference, extend by design.
- ❌ Design memory inside agents — statelessness is settled (Worker Contract); memory
      lives here.
