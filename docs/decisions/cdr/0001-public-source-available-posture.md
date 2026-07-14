# CDR-0001: Public repository with a source-available, all-rights-reserved license

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-14 |
| **Decision-maker** | Stakeholder (Liliana) — "hagámoslo público por ahora" |
| **Consulted** | CTO (this proposal) |
| **Category** | Legal / Strategy |
| **Related** | ARF-08, FA-05, [LICENSE](../../../LICENSE), [SPEC-0008](../../../specs/SPEC-0008-governance-closeout.md), ADR-0003 |

## Context

The repository had no license (ARF-08) — legal exposure the Final Audit flagged before
any external sharing (FA-05). Separately, branch protection is unavailable on private
free-tier repositories (M1's AC-4 gap), while public repositories get it free. The
stakeholder chose public visibility.

## Decision

**The repository becomes public, under a source-available, all-rights-reserved
license**: viewing, evaluation-cloning, and attribution-referencing permitted; use,
modification, distribution, and commercial exploitation require written consent.

## Options considered

| Option | Upside | Downside | Cost/Risk |
|--------|--------|----------|-----------|
| **A. Public + all rights reserved (chosen)** | Branch protection free; visibility/portfolio value; posture stays reversible toward permissive | No community contribution rights (by design, for now) | Someone ignores the license — low damage at this stage, enforceable later |
| B. Public + MIT/Apache | Community-friendly | **Irreversible** — rights granted cannot be recalled; premature before a commercialization strategy exists | Forecloses the business model |
| C. Stay private + GitHub Pro | Protection without exposure | Monthly cost; loses visibility benefits | Spend without a validated need |

## Consequences

- **Commitments:** LICENSE file maintained; visibility flip executed with M8's merge
  (LICENSE lands first — FA-05's ordering honored).
- **Forecloses:** nothing — this is a **two-way door toward permissive** (can relax
  later) and can even return to private if needed.
- **Risks accepted:** public code can be copied regardless of license; accepted by the
  decision-maker explicitly.

## Success measures

Branch protection active (M1 AC-4 closed); no licensing incidents; posture reviewed
when discovery produces a commercialization strategy (OQ-5's post-discovery CDR review).

## Reversibility

Two-way door: private↔public and reserved→permissive are both available; only
permissive→reserved is not (which is why permissive was not chosen today).
