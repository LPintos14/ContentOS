# SPEC-0008: Governance Closeout (Milestone M8)

| Field | Value |
|-------|-------|
| **Status** | Approved |
| **Revision** | 1 |
| **Owner** | CTO |
| **Date** | 2026-07-14 |
| **Related** | Roadmap M8 (approved), ARF-08/FA-05 ([CDR-0001](../docs/decisions/cdr/0001-public-source-available-posture.md)), OQ-9 ([CDR-0002](../docs/decisions/cdr/0002-management-agent-specs-on-demand.md)), OQ-16 ([CDR-0003](../docs/decisions/cdr/0003-quality-manager-audits-the-curator.md)), OQ-2/OQ-18 (scheduled), FA-01 (retires), M1 AC-4 (completes) |

> Approval basis: the stakeholder-approved roadmap defines M8; the stakeholder decided
> public visibility ("hagámoslo público por ahora") — recorded as CDR-0001.

## 1. Summary

The roadmap's governance debt is retired: the **LICENSE** lands with the company's
**first three CDRs** (visibility posture, management-agent staffing, knowledge-audit
independence); the **backup/DR machinery** ships with its first **verified restore
drill**; the operating reviews (OQ-2 approval SLAs, OQ-18 channel sufficiency) are
**registered as parked tasks in the real engine** (resume 2026-08-14); and — on merge —
the repository **goes public and `main` gains branch protection**, completing M1's AC-4
and retiring the FA-01 bootstrap exception.

## 2. Requirements

- **FR-1** `LICENSE` (source-available, all rights reserved) + CDR-0001; the visibility
  flip happens **after** the LICENSE merges (FA-05 ordering), followed by branch
  protection (PRs + `gates` check required) and an AC-4 verification.
- **FR-2** CDR-0002 decides OQ-9 (management agent specs: on staffing demand, by the
  proven worker pattern, trigger named). CDR-0003 decides OQ-16 (QM audits the Curator,
  annually + the continuous mechanical layer).
- **FR-3** `scripts/backup_mirror.py`: dated `git bundle` + automatic restore
  verification (clone + HEAD compare) + `drill` event logged. First drill executed.
- **FR-4** DR runbook (`docs/guides/disaster-recovery-runbook.md`) covering the five
  infrastructure scenarios with cadences.
- **FR-5** OQ-2 and OQ-18 reviews registered as engine tasks, parked to 2026-08-14
  (one operating month), auto-resuming by ADR-0006's detection-on-read.
- **FR-6** Root README gains its License section (readme-template compliance).

## 3. Acceptance criteria

- [ ] AC-1 LICENSE present; CDR-0001..0003 accepted and indexed.
- [ ] AC-2 A backup drill runs verified end-to-end (test + live run logged as an event).
- [ ] AC-3 The governance review tasks exist, parked with resume dates (committed to
      the task stream).
- [ ] AC-4 *(post-merge)* Repo public, branch protection on, direct push rejected —
      M1's AC-4 closed, FA-01 retired.
- [ ] AC-5 Final traceability: zero unresolved items (§5).
- [ ] AC-6 Prior suite green; battery clean.

## 4. Rollback & migration

- **Rollback:** revert the PR (docs + script are additive); visibility/protection are
  reversible platform toggles (CDR-0001 records the two-way door). Migration: none.

## 5. Final traceability (the roadmap's 38 + audit/enterprise additions)

- **ARF-01..09:** all closed (01 M0-commit, 02/06 M1, 03 M3, 04/05/09 M2, 07 M4,
  08 this milestone).
- **REV-1..11:** all absorbed/implemented (REV-8 M2, REV-9 M6, REV-10 M3, REV-11a–d
  M1/M2/M5 + trigger rows).
- **FA-01..08:** FA-01 retires at this milestone's protection flip; FA-08 retired at
  M2; the rest closed/tracked as recorded in the audit.
- **OQ-1..19:** technical OQs all closed by ADRs 0003–0011; OQ-2/OQ-18 scheduled as
  parked tasks (FR-5); OQ-9/OQ-16 decided (CDR-0002/0003); business OQs (1, 5, 6, 7)
  remain deferred-with-trigger pending discovery — by design, with owners.

## 6. Rollout & metrics

Single PR → CI green → stakeholder approval → merge → **public + protection + AC-4
verification** → the Implementation Roadmap is complete. Success metric: the framework
governs itself with zero standing exceptions.
