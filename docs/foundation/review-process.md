# Review Process

> Foundation #16. How changes are reviewed and approved. Applies to **all** changes —
> code, docs, decisions, and specs alike.

## Principle

Nothing reaches `main` unreviewed. Review is how the company thinks together and how
quality becomes a habit rather than a hope.

## The unit of review: the Pull Request

- Every change is a PR against `main` from a short-lived branch
  ([branch-strategy.md](branch-strategy.md)).
- A PR is **small and single-purpose.** If a reviewer needs an afternoon, the PR is too big.
- The PR description states **what**, **why**, and **how to verify**, and links its SPEC,
  ADR/CDR, or issue.

## Required approvals

| Change type | Reviewers |
|-------------|-----------|
| Code | ≥ 1 qualified engineer (2 for critical paths) |
| Architecture (ADR) | The architecture owner + 1 engineer |
| Company decision (CDR) | The accountable decision-maker + 1 stakeholder |
| Specification (SPEC) | The owning role + 1 implementer |
| Foundation/docs | The document owner |

The author never approves their own change.

## What reviewers check

1. **Correctness** — does it do what it claims, including edge cases?
2. **Fit** — does it match the SPEC and the [standards](coding-standards.md)?
3. **Clarity** — will the next reader understand it?
4. **Tests & docs** — present, meaningful, and updated?
5. **Risk** — security, privacy, performance, blast radius.

Automated [quality gates](quality-standards.md) run first; humans review meaning, not
formatting.

## Conduct

- Critique the change, not the person. Ask, don't command.
- The author responds to every comment (resolve, fix, or discuss) — none are ignored.
- Blocking concerns are explicit; preferences are labeled "nit."
- Disagreement that can't resolve escalates to the relevant owner and, if architectural,
  becomes an [ADR](../decisions/adr/).

## Merge

Once approved and green, the author (or automation) squash-merges per
[branch-strategy.md](branch-strategy.md) and deletes the branch.
