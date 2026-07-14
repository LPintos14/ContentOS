# ADR-0008: Two-tier eval harness, runner-agnostic cases

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-14 |
| **Deciders** | CTO; Stakeholder (via approved roadmap M5 + REV-11c) |
| **Owner** | CTO |
| **Supersedes** | — |
| **Related** | [SPEC-0005](../../../specs/SPEC-0005-worker-prompts-evals.md), OQ-8, REV-11c (eval tiering), knowledge design §9 (eval-gated prompt changes) |

## Context

Prompt changes must be eval-gated (knowledge design §9), but CI has no model access by
design (no API keys leave the local keychain — ADR-0003 secrets posture), model calls
cost money (CFO category), and model outputs are nondeterministic (the roadmap's named
M5 risk). OQ-8 asks which harness; REV-11c requires tiering so eval cost scales.

## Decision

**A two-tier harness with runner-agnostic JSON cases:**

- **Tier 1 — structural, deterministic, in CI on every change.** Checks the prompt
  *artifact*: required sections present (template compliance), required guardrail
  phrases present (the invariants each worker's safety depends on — e.g. the Reviewer's
  own-work refusal), version + changelog discipline, well-formed case files. No model,
  no network, no flakes.
- **Tier 2 — behavioral, on-demand/nightly, local where keys live.** Golden-task cases
  run against a real model through `CONTENTOS_MODEL_CMD` (any command: prompt+input on
  stdin → response on stdout). Expectations are **properties** (contains_any,
  not_contains, regex), never exact matches. Without a runner configured the harness
  reports `SKIPPED` explicitly — a skipped eval is visible, never silent.

The case format is the contract, not the runner: any model, vendor, or future harness
that honors stdin/stdout + the property schema plugs in unchanged.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **A. Two tiers, agnostic cases (chosen)** | CI stays deterministic and free; behavioral truth still enforced where keys live; vendor-portable | Structural checks can't catch semantic regressions alone — accepted: Tier 2 exists precisely for that |
| B. Full LLM evals in CI | Strongest gate | Keys in CI (violates secrets posture), spend per push, nondeterministic gate = flaky merges |
| C. No behavioral tier (structural only) | Simplest | A prompt can pass structure and fail its job — the rubber-stamp failure the canary criterion forbids |

## Consequences

- **Positive:** prompt changes get a real gate today at zero CI cost; eval economics
  scale by tiering (the ER-08 concern); the format survives harness replacement.
- **Trade-offs:** behavioral runs depend on operator discipline until M7's Watchdog
  schedules them — logged as a follow-up for the digest.
- **Follow-ups:** Tier 2 results should land as events (`eval.*` stream) when M7 wires
  monitoring; N-run majority voting for gate decisions when behavioral runs become
  blocking.

## Compliance

CI runs Tier 1 on every change; the canary test proves a degraded prompt fails; OQ-8 is
closed.
