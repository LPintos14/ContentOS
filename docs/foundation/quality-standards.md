# Quality Standards

> Foundation #20. The non-negotiable bar every change must clear. These are the gates that
> keep `main` releasable.

## The quality gate

A change may merge to `main` only when **all** of the following are true. This is enforced
by CI, not by goodwill.

| Gate | Requirement |
|------|-------------|
| **Builds** | The project builds cleanly with no errors. |
| **Formatted** | Auto-formatter reports no changes. |
| **Linted** | Linter passes with zero errors and no new warnings. |
| **Tested** | All tests pass. New behavior has new tests. |
| **Covered** | Coverage meets the threshold (below). |
| **Typed** | Type checks pass where the language supports them. |
| **Documented** | Docs and `CHANGELOG.md` updated in the same PR. |
| **Secure** | Dependency & secret scans pass. No secrets committed. |
| **Reviewed** | Approved per the [review process](review-process.md). |
| **Traceable** | Linked to a SPEC, ADR/CDR, or issue. |

## Coverage

- **Baseline:** 80% line coverage on new and changed code.
- **Critical paths** (auth, billing, data integrity, anything money- or privacy-touching):
  higher bar set in the relevant SPEC.
- Coverage may not decrease. A drop fails the gate.

## Definition of Done

A unit of work is **done** when:

1. It fulfills its SPEC's acceptance criteria.
2. It passes every quality gate above.
3. Its documentation and changelog are updated.
4. It is deployed to staging and observed healthy (once the product runs).

"Done" never means "works on my machine."

## Non-functional bars

Where a feature has performance, availability, or security requirements, its SPEC states
the numeric targets, and they are tested. Unmeasured requirements are not requirements.

## Escalation

If the gate is wrong (too strict, too loose, missing), that is fixed by changing this
document via the [review process](review-process.md) — never by bypassing the gate.
Exceptions to a gate require explicit, time-boxed sign-off recorded in the PR.
