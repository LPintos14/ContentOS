# ADR-0003: GitHub as the consolidated platform

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-11 |
| **Deciders** | CTO (proposal, Infrastructure Design §2); Stakeholder (approval of that design and of Roadmap M1) |
| **Owner** | CTO |
| **Supersedes** | — |
| **Related** | [Infrastructure Design](../../../artifacts/infrastructure-design-2026-07-11.md), [SPEC-0001](../../../specs/SPEC-0001-automated-gates.md), OQ-3, ARF-01/02 |

## Context

The approved Infrastructure Design proposed a single-platform stance under ASM-3
(minimal budget): as few providers as possible, each addition an exception-ADR. OQ-3
("which platform hosts CI/secrets?") remained open pending ratification. M1 implements
CI and branch protection, which requires the platform decision to be final.

## Decision

**GitHub is the consolidated platform**: repositories (framework + instance repos),
CI/CD (Actions), access control, branch protection, releases, and cold-archive hosting
(release assets). The local machine plus the OS keychain carry the working environment
and the two current secret classes. Model/API providers are workload vendors, not
platform.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **A. GitHub only (chosen)** | Already in use and authenticated; Actions free tier fits; one bill, one access model; git-native fits the whole knowledge design | Provider concentration (hedged by monthly bundle mirrors, per the DR design) |
| B. GitHub + dedicated CI (e.g. separate CI SaaS) | Marginally richer CI features | Second provider, second bill, second access surface — no workload demands it |
| C. Self-hosted git + CI | Full control | Operational burden a solo-founder company cannot justify; violates boring-first |

## Consequences

- **Positive:** M1 lands with zero new accounts or spend; the DR provider-loss scenario
  already covers the concentration risk (monthly `git bundle` mirrors + offline copy).
- **Trade-offs:** GitHub outages pause CI (git itself keeps working, distributed); free-tier
  CI minutes are a watched cost (trigger row exists: > free tier ×2 → optimization ADR).
- **Follow-ups:** none — exceptions to single-platform require their own ADR per the
  Infrastructure Design.

## Compliance

The CI workflow, branch protection, and archive hosting all live on GitHub; any PR
introducing a second platform without an ADR fails review. OQ-3 is closed.
