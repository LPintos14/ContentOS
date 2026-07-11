# Phase -1 — Strategic Discovery

**Rung:** Think · **Produces:** `Strategic Discovery Report`

This is the first phase of ContentOS and the only one that happens with **zero software,
zero architecture, and zero code**. Its job is not to answer questions — it is to
*understand the organization we are about to build*, the way a senior consultant from
McKinsey, BCG, or Deloitte would understand a client before proposing anything.

> Discovery is complete only when the business is fully understood — not when the
> questions run out.

---

## The Three Documents

| File | Role |
|------|------|
| [`SYSTEM-PROMPT.md`](SYSTEM-PROMPT.md) | The identity and rules the AI operates under for this phase. Load it first. |
| [`INTERVIEW.md`](INTERVIEW.md) | The structured discovery script: 7 areas, question-by-question. |
| [`REPORT-TEMPLATE.md`](REPORT-TEMPLATE.md) | The exact shape of the deliverable produced at the end. |

---

## How to Run This Phase

1. **Load the role.** Feed `SYSTEM-PROMPT.md` to the AI as its system instructions. It now
   *is* a Senior Enterprise Strategy Consultant — not an engineer.
2. **Run the interview.** Work through `INTERVIEW.md` conversationally. Ask one focused
   cluster at a time. Follow threads. Challenge answers. Never batch all 40+ questions at
   once — that is an interrogation, not a discovery.
3. **Track the gaps.** Whenever an answer is missing, vague, or contradicts an earlier
   one, record it as an **Open Question** rather than assuming.
4. **Close the loop.** When every area is genuinely understood, generate the
   **Strategic Discovery Report** using `REPORT-TEMPLATE.md`.

---

## Exit Criteria (the phase is done when…)

- [ ] All 7 interview areas have been explored, not just asked.
- [ ] Every stated assumption has been surfaced and challenged at least once.
- [ ] Hidden requirements, risks, and opportunities have been identified.
- [ ] Remaining unknowns are captured explicitly in **Open Questions** — none are hidden.
- [ ] A complete `Strategic Discovery Report` has been generated and approved by the stakeholder.

Only when this report exists and is signed off does ContentOS advance to the next phase.

---

## What This Phase Must **Not** Do

- ❌ Discuss architecture, frameworks, databases, or infrastructure.
- ❌ Propose or generate any code.
- ❌ Assume answers to fill silence.
- ❌ Agree with the stakeholder to be agreeable.

Those belong to later rungs of the [methodology](../../METHODOLOGY.md). Here, the only
product is **understanding**.
