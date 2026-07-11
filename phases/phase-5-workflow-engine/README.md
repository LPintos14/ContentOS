# Phase 5 — Workflow Engine

**Rung:** Design · **Produces:** `Workflow Engine Design` · **Self-Review:** required

Design the **complete Workflow Engine**: the machinery that moves every task through the
organization — from brief to done — with delegation, scheduling, approvals, retries,
recovery, parallelism, dependencies, events, monitoring, and explicitly enumerated human
intervention points. This is the engine the current phase-gate orchestrator grows into,
and it settles the execution contract that Architecture Review finding ARF-07 demanded.

> Do not generate code. Include decision trees.

---

## The Documents

| File | Role |
|------|------|
| [`SYSTEM-PROMPT.md`](SYSTEM-PROMPT.md) | The engine-designer role, layered on the [master prompt](../../prompts/master-prompt.md). |
| [`DESIGN-GUIDE.md`](DESIGN-GUIDE.md) | The 11 aspects, state-machine discipline, and decision-tree requirements. |
| [`REPORT-TEMPLATE.md`](REPORT-TEMPLATE.md) | The Workflow Engine Design format. |
| [`phase.json`](phase.json) | Manifest — opts into the [Self-Review gate](../../prompts/self-review.md). |

## How to Run This Phase

1. **Load the roles.** Master prompt in force; layer `SYSTEM-PROMPT.md` on top.
2. **Inherit, don't reinvent.** The engine executes the approved designs: the Worker
   Contract (Phase 4), decision rights (Phases 2–3), and the failure typing are inputs —
   the engine gives them runtime semantics.
3. **Design the task lifecycle first** — every other aspect hangs off the state machine.
4. **Cover all 11 aspects** from `DESIGN-GUIDE.md`, with decision trees where the guide
   requires them.
5. **Enumerate human intervention points exhaustively** — a finite, closed list; anything
   not on it is autonomous by design.
6. **Run the [Self-Review](../../prompts/self-review.md)** loop until production quality,
   then seek approval.

## Exit Criteria

- [ ] All 11 aspects are designed (lifecycle, delegation, scheduling, approvals, retries,
      recovery, parallel execution, dependencies, events, monitoring, human intervention).
- [ ] The task lifecycle is a complete state machine — every state has entry conditions,
      exit transitions, and an owner; no dead ends.
- [ ] Decision trees are included for failure handling, approval routing, and escalation.
- [ ] Human intervention points are a finite, explicit, closed list.
- [ ] The engine is consistent with the approved Worker Contract, decision rights, and
      failure typing — divergences are declared revisions.
- [ ] No code was generated — the deliverable is design only.
- [ ] The Workflow Engine Design exists in `artifacts/` and is approved.

## What This Phase Must Not Do

- ❌ Generate code — state machines and trees are described, not implemented.
- ❌ Add human touchpoints casually — every one must justify why automation cannot decide.
- ❌ Contradict approved designs silently — the engine executes them or revises them on
      the record.
