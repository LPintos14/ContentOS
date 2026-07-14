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

## CI check mapping

Each documented gate maps to a named, committed check (SPEC-0001 / M1). A gate without
a check is a documented wish; adding a gate means adding its check in the same change.

| Gate | Check | Where |
|------|-------|-------|
| Documentation integrity | `check-links` | `scripts/check_links.py` |
| Orchestrator/manifest trust (plugin contract) | `validate-manifests` | `scripts/validate_manifests.py` + `orchestrator/schemas/phase.schema.json` |
| One source of truth (ARF-06) | `check-drift` | `scripts/check_drift.py` |
| No secrets committed | `check-secrets` | `scripts/check_secrets.py` |
| Gate logic itself | orchestrator tests | `tests/` |
| Eval-gated prompt changes | `eval-prompts` (structural tier) | `scripts/eval_prompts.py` + `prompts/workers/evals/` |
| Index freshness + learnings citation discipline | `check-index` | `scripts/check_index.py` |
| Decision↔artifact navigation contract | `audit-links` | `scripts/audit_links.py` |
| All of the above on every change | `ci` workflow | `.github/workflows/ci.yml` |

Code-era gates (format, lint, types, coverage) join this table when the first product
code lands, per their milestones.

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
