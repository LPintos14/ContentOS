# Phase 2 — Organization Design

**Rung:** Design · **Produces:** `Organization Design Document` · **Self-Review:** required

The Chief Software Architect designs the **complete organization** — not software. The
deliverable is the company's operating structure across six layers, with every role fully
specified before anything is built. In an AI-native company, a "role" may be filled by a
human, an AI agent, or a hybrid; the design is the same either way.

> Do not implement anything. Design only.

---

## The Documents

| File | Role |
|------|------|
| [`SYSTEM-PROMPT.md`](SYSTEM-PROMPT.md) | The designer role, layered on the [master prompt](../../prompts/master-prompt.md). |
| [`DESIGN-GUIDE.md`](DESIGN-GUIDE.md) | The six layers and the nine attributes every role must define. |
| [`REPORT-TEMPLATE.md`](REPORT-TEMPLATE.md) | The Organization Design Document format. |
| [`phase.json`](phase.json) | Manifest — opts into the [Self-Review gate](../../prompts/self-review.md). |

## How to Run This Phase

1. **Load the roles.** Master prompt in force; layer `SYSTEM-PROMPT.md` on top.
2. **Start from the business.** The [Strategic Discovery Report](../phase-minus1-strategic-discovery/)
   and the approved [Architecture Review](../phase-1-architecture-review/) are the inputs.
   Where discovery has not run, state the assumptions explicitly.
3. **Design layer by layer** following `DESIGN-GUIDE.md`: Executive → Management → Worker
   → Infrastructure → Knowledge → Automation.
4. **Specify every role completely.** All nine attributes, no placeholders. A role you
   cannot specify is a role you do not understand yet.
5. **Wire the organization.** Communication paths, decision rights, and escalation rules
   must connect — no orphan roles, no dead-end escalations.
6. **Run the [Self-Review](../../prompts/self-review.md)** loop until production quality,
   then seek approval.

## Exit Criteria

- [ ] All six layers are designed, with at least the roles the business requires.
- [ ] Every role defines all nine attributes — no placeholders.
- [ ] Every decision type has exactly one owning role.
- [ ] Every escalation path terminates at a role with authority to decide.
- [ ] Human vs. AI vs. hybrid assignment is explicit for every role.
- [ ] Nothing was implemented — the deliverable is design only.
- [ ] The Organization Design Document exists in `artifacts/` and is approved.

## What This Phase Must Not Do

- ❌ Implement anything — no code, no tooling, no automations.
- ❌ Leave a role half-specified ("TBD" is a finding, not an attribute).
- ❌ Design roles for technology's sake; every role traces to a business need.
