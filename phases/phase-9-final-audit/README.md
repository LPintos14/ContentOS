# Phase 9 — Final Audit

**Rung:** Document · **Produces:** `Final Audit Report` · **Self-Review:** required

The last gate before code. A **complete project audit** across 11 areas — architecture
through testing — hunting weaknesses, bottlenecks, technical debt, missing documentation,
and security risks. Documentation defects found are **fixed in this phase, in the same
change**; everything else lands as a tracked finding. The audit renders an explicit
verdict:

> **Only after the audit passes may implementation begin.**

---

## The Documents

| File | Role |
|------|------|
| [`SYSTEM-PROMPT.md`](SYSTEM-PROMPT.md) | The auditor role, layered on the [master prompt](../../prompts/master-prompt.md). |
| [`AUDIT-GUIDE.md`](AUDIT-GUIDE.md) | The 11 audit areas, the finding taxonomy, and the verdict rules. |
| [`REPORT-TEMPLATE.md`](REPORT-TEMPLATE.md) | The Final Audit Report format. |
| [`phase.json`](phase.json) | Manifest — opts into the [Self-Review gate](../../prompts/self-review.md). |

## How to Run This Phase

1. **Load the roles.** Master prompt in force; layer `SYSTEM-PROMPT.md` on top.
2. **Audit evidence, not intentions.** Run the mechanical checks (links, schemas, secret
   scan, traceability); read the actual files; verify sample chains by hand.
3. **Cover all 11 areas** from `AUDIT-GUIDE.md`; each yields findings or a justified
   clean pass.
4. **Fix documentation defects now** — "update every document" is part of the audit, not
   a follow-up.
5. **Render the verdict** — pass, pass-with-conditions (each condition tracked), or fail
   (implementation stays blocked).
6. **Run the [Self-Review](../../prompts/self-review.md)** loop, then seek approval.

## Exit Criteria

- [ ] All 11 areas were audited with evidence; clean passes are justified.
- [ ] Findings are recorded across the five hunt categories (weaknesses, bottlenecks,
      technical debt, missing documentation, security risks).
- [ ] Every documentation defect found was fixed in this phase's change.
- [ ] Every non-documentation finding traces to the roadmap, a ticket, or a recorded
      accepted-exception.
- [ ] An explicit verdict is rendered; conditions (if any) are tracked items.
- [ ] Nothing was implemented — audit and doc updates only.
- [ ] The Final Audit Report exists in `artifacts/` and is approved.

## What This Phase Must Not Do

- ❌ Implement anything beyond documentation fixes.
- ❌ Pass the audit on intentions ("M1 will fix it") without recording the gap as a
      condition.
- ❌ Soften findings — this is the last honest look before the company builds on it.
