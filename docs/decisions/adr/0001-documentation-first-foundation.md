# ADR-0001: Documentation-first enterprise foundation

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-11 |
| **Deciders** | Founding Principal Software Architect |
| **Owner** | Architecture |
| **Supersedes** | — |
| **Related** | [Engineering Handbook](../../README.md), [METHODOLOGY.md](../../../METHODOLOGY.md) |

## Context

ContentOS is being bootstrapped as the foundation of an enterprise AI software company.
Before any business is designed or any production code is written, the repository needs a
governance foundation: standards, conventions, templates, and processes. Without this,
early velocity produces long-term inconsistency, undocumented decisions, and unmaintainable
growth — the failure mode the [methodology](../../../METHODOLOGY.md) exists to prevent.

## Decision

We will establish a **documentation-first foundation** before implementation: a single
[Engineering Handbook](../../README.md) holding 20 foundational standards, five reusable
templates (ADR, CDR, SPEC, prompt, README), and an append-only decision log split into
**ADRs** (technical) and **CDRs** (company). Documentation lives in-repo as
docs-as-code and is reviewed like code. No production code is written until this exists.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **A. Documentation-first foundation (chosen)** | Consistency and traceability from day one; onboarding is trivial; decisions are preserved | Upfront effort before any code |
| B. Code-first, document later | Fastest initial output | Conventions never converge; decisions lost; the exact failure the methodology forbids |
| C. External wiki for docs | Familiar tooling | Docs drift from code; no review; two sources of truth |

Option A is the only one consistent with the *Document before implementing* rung.

## Consequences

- **Positive:** every future change has standards to follow and templates to reuse;
  decisions are permanent and discoverable; the repo scales without a rewrite.
- **Trade-off:** contributors must keep docs updated in the same change as behavior — a
  cost we accept and enforce via [review](../../foundation/review-process.md).
- **Follow-ups:** language-specific coding addenda and CI enforcement of the
  [quality gates](../../foundation/quality-standards.md) will be added when the Implement
  rung begins.

## Compliance

The [review process](../../foundation/review-process.md) rejects changes that add behavior
without corresponding documentation, and the [handbook index](../../README.md) is the
checklist that every foundation remains present and owned.
