# SPEC-NNNN: <feature name>

> **Specification.** The contract for a unit of work, written and approved *before*
> implementation (the Document rung). Copy to `specs/SPEC-NNNN-<slug>.md`. A spec is
> supersedable: mark it `Superseded by SPEC-NNNN` when replaced.

| Field | Value |
|-------|-------|
| **Status** | `Draft` \| `In Review` \| `Approved` \| `Implemented` \| `Superseded by SPEC-NNNN` |
| **Revision** | `1` |
| **Owner** | `<accountable role>` |
| **Date** | `YYYY-MM-DD` |
| **Related** | `<ADR-NNNN, CDR-NNNN, issues>` |

## 1. Summary

One paragraph: what this is and why it exists. A reader should grasp the whole scope here.

## 2. Problem & goals

- **Problem:** what is wrong or missing today.
- **Goals:** the outcomes this must achieve.
- **Non-goals:** what this explicitly does *not* address (prevents scope creep).

## 3. Users & scenarios

Who uses this and the concrete scenarios it serves. Reference the
[stakeholder map](../../phases/phase-minus1-strategic-discovery/) where relevant.

## 4. Requirements

- **Functional:** numbered, testable statements (`FR-1`, `FR-2`, …).
- **Non-functional:** performance, security, privacy, availability — with **numeric
  targets**, not adjectives.

## 5. Design overview

The intended approach at a conceptual level — data, flows, boundaries, interfaces. Deep
technical choices are their own [ADRs](adr-template.md), linked here.

## 6. Acceptance criteria

The checklist that defines "done." Each item is objectively verifiable and maps to a test.

- [ ] `AC-1` …
- [ ] `AC-2` …

## 7. Risks & open questions

Known risks, dependencies, and anything still undecided. Nothing hidden.

## 8. Rollout & metrics

How it ships (flags, phases) and how we will measure that it worked.
