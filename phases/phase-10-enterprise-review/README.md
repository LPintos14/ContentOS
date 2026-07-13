# Phase 10 — Enterprise Readiness Review

**Rung:** Document · **Produces:** `Enterprise Architecture Review` · **Self-Review:** required

The final gate. Runs the [Final Enterprise Review](../../prompts/final-review.md) — the
most aggressive review in the system — against the **entire project**, under scale
assumptions the company does not yet have: multiple organizations, multiple domains,
thousands of agents, millions of executions, enterprise customers, cloud, and a plugin
ecosystem.

The test is architectural: choices must survive that scale **by swapping implementations
behind abstractions, never by redesign**. Anything that fails is fixed now, on paper,
where it is cheap.

> Only when the project reaches production-level architecture may implementation begin.

---

## The Documents

| File | Role |
|------|------|
| [`../../prompts/final-review.md`](../../prompts/final-review.md) | The governing prompt (verbatim) and its gate checklist — this phase's system prompt. |
| [`REPORT-TEMPLATE.md`](REPORT-TEMPLATE.md) | The Enterprise Architecture Review format. |
| [`phase.json`](phase.json) | Manifest — opts into the [Self-Review gate](../../prompts/self-review.md). |

## How to Run This Phase

1. **Load the roles.** Master prompt in force; the final-review prompt on top.
2. **Assume the seven scales.** Every judgment is made at 1000×, not today.
3. **Apply the 11 enterprise lenses** to the whole project; review every document.
4. **Update every recommendation** — roadmap scopes and trigger tables get amended where
   scale demands (as declared revisions, never silent edits of approved artifacts).
5. **Rewrite what is substandard** — living docs now; approved artifacts via revision;
   anything larger gets a named rewrite ticket in a milestone.
6. **Render the verdict** and run the per-phase [Self-Review](../../prompts/self-review.md).

## Exit Criteria

- [ ] Every review area was tested against the seven scale assumptions.
- [ ] All 11 enterprise lenses were applied with findings or justified clean passes.
- [ ] Every document in the repository was reviewed.
- [ ] Every standing recommendation was re-examined; amendments are declared revisions.
- [ ] Everything below enterprise quality was rewritten or carries a named rewrite ticket.
- [ ] An explicit verdict states whether production-level architecture is reached.
- [ ] The Enterprise Architecture Review exists in `artifacts/` and is approved.

## What This Phase Must Not Do

- ❌ Judge at today's scale — the whole point is the 1000× stress test.
- ❌ Accept "we'll redesign when we get there" — re-implementation later is fine;
      redesign later is a flaw now.
- ❌ Edit approved artifacts silently — amendments are revisions on the record.
