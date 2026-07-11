# Worker System Design

> The deliverable of Phase 4. Design only — prompts, tools, and evals get built in the
> Implement rung. Copy to `artifacts/worker-system-design-<YYYY-MM-DD>.md`.

**Project:** `<name>`
**Designer:** Chief Software Architect (CTO)
**Date:** `<YYYY-MM-DD>`
**Base documents:** `<the approved organization + executive designs>`
**Status:** `Draft | Under Review | Approved`

---

## 1. Executive Summary

The worker system in one page: how many workers, the contract they share, the
single-responsibility guarantee, and any splits or additions made to the base organization.

## 2. The Worker Contract

The system-level rules every worker inherits (engagement envelope, statelessness,
idempotency, failure typing, logging standard). State them once here; specs below do not
repeat them.

## 3. Coverage

| Worker-layer role (org of record) | Worker(s) here | Notes |
|-----------------------------------|----------------|-------|

Declared-future workers appear with their staffing trigger.

## 4. Worker Specifications

Each worker, using exactly this shape:

### `<Worker name>` `[AI]` — reports to `<manager/executive>`
1. **Single responsibility:** (one sentence, no "and")
2. **Mission:**
3. **Inputs:**
4. **Outputs:**
5. **Memory:**
6. **Tools:**
7. **Knowledge sources:**
8. **Failure recovery:**
9. **Retry strategy:**
10. **Logging:**
11. **Examples:**
12. **Tests:**

## 5. Splits and Additions

Workers split (single-responsibility violations found) or added versus the base
organization, each as a named revision (`REV-N`, continuing the numbering of record).

## 6. Engagement Lifecycle

The uniform lifecycle: brief → run → deliver → gate → learn, and which role owns each step.

## 7. Open Questions

What this design could not settle, and which decision (ADR/CDR) or phase settles it.

---

### Sign-off
- **Designer:** Chief Software Architect (CTO) · `<date>`
- **Approved by:** `<stakeholder>` · `<date>`

> On approval, each worker spec becomes the source for its prompt specification
> (prompt-template.md) in the Implement rung.
