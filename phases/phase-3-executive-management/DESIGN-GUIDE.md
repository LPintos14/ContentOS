# Phase 3 — Executive Design Guide

How to specify an executive, and how to revise the approved organization without drift.

---

## The 11 attributes — how to write each

1. **Mission** — one sentence; the outcome the company holds this executive accountable for.
2. **Responsibilities** — recurring executive duties. Direction-setting verbs, not task lists.
3. **Decision authority** — what this executive decides *finally* (within budget/strategy
   set by the CEO), and the explicit limits.
4. **KPIs** — the numbers that tell the board (here: the CEO) the executive is succeeding.
5. **Communication model** — cadences and channels: to the CEO, to peers, to their departments.
6. **Department ownership** — which departments/roles report into this executive. Every
   Phase 2 role appears under exactly one executive.
7. **Budget ownership** — which spend categories this executive owns; who approves totals.
8. **Escalation model** — what must come *up* to them, what they must push *up* to the CEO,
   with triggers and SLAs.
9. **Expected deliverables** — the recurring artifacts this executive owes (reports,
   plans, decisions), with cadence.
10. **Failure handling** — how failure is detected (missed KPIs, reversed decisions,
    breached SLAs) and the response ladder: correct → constrain → replace. For AI
    executives, replacement = re-staffing the role (new prompt/model/config) with a
    post-mortem; for the human CEO, be honest: mitigation, not replacement.
11. **Success criteria** — what "this executive worked" looks like at 12 months;
    qualitative + the KPI thresholds.

## Reconciliation rules (against the approved Phase 2 design)

- **Every change is a named revision** (`REV-N`) with: what changes, why, and which Phase 2
  section it touches (roles, decision matrix, escalation map, trajectory).
- **No orphan roles.** The Phase 2 role map must be totally covered by the five
  departments. Automation-layer systems (Orchestrator, Watchdog) also get an owner.
- **Decision rights stay unique.** If an executive takes a decision type that Phase 2
  assigned elsewhere, the matrix row moves — recorded as a revision, one owner always.
- **Escalation stays acyclic** and still terminates at the CEO.
- **The approved Phase 2 document is not edited.** This phase's artifact *supersedes the
  affected sections* and says so; the Knowledge Curator's index points forward.

## Design cautions

- An executive with no deliverables is a title, not a role.
- Budget lines that no executive owns get spent by nobody and audited by nobody.
- Failure handling that names no detector will never fire.
- In a solo-founder company, executives are *roles the founder delegates to agents* —
  design them so the human CEO reviews outcomes, not steps.
