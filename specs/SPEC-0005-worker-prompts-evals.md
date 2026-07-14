# SPEC-0005: Worker Prompts & Eval Harness (Milestone M5)

| Field | Value |
|-------|-------|
| **Status** | Approved |
| **Revision** | 1 |
| **Owner** | CTO |
| **Date** | 2026-07-14 |
| **Related** | Roadmap M5 (approved), [Worker System Design](../artifacts/worker-system-design-2026-07-11.md) §4, REV-11c, OQ-8 ([ADR-0008](../docs/decisions/adr/0008-two-tier-eval-harness.md)), OQ-4/OQ-10 ([ADR-0009](../docs/decisions/adr/0009-agent-identity-and-own-work.md)), OQ-15 ([ADR-0010](../docs/decisions/adr/0010-context-budget-in-items-and-bytes.md)) |

> Approval basis: the stakeholder-approved roadmap defines M5's charter; the approved
> enterprise review (REV-11c) widens the identity ADR and adds eval tiering. The prompt
> content derives from the approved Phase 4 worker specifications.

## 1. Summary

The four workers become **versioned, eval-gated prompt specs** under `prompts/workers/`,
each with a golden-task eval suite in a runner-agnostic case format. A two-tier harness
(ADR-0008) enforces them: **Tier 1 (structural)** runs deterministically in CI on every
change — template compliance, guardrail invariants, version discipline; **Tier 2
(behavioral)** runs the golden tasks against a real model when a runner is configured,
and skips explicitly (never silently) when not.

## 2. Requirements

- **FR-1** Four prompt specs (`discovery-consultant`, `engineer`, `reviewer`,
  `technical-writer`) per the prompt template: ID, version, role, inputs, instructions,
  output contract, guardrails, evaluation pointer, changelog. Content derives from the
  Phase 4 twelve-attribute specs.
- **FR-2** Eval case files (`prompts/workers/evals/<worker>.json`), runner-agnostic:
  `structural` (required sections + required guardrail phrases) and `behavioral`
  (golden-task inputs + expected output **properties**: contains_any / not_contains /
  regex — never exact match).
- **FR-3** `scripts/eval_prompts.py`: Tier 1 always; Tier 2 iff `CONTENTOS_MODEL_CMD`
  is set (a command receiving the prompt+input on stdin, emitting the response on
  stdout); explicit `SKIPPED` reporting otherwise. Non-zero exit on any failure.
- **FR-4** CI runs Tier 1 on every push/PR (the eval gate for prompt changes).
- **FR-5** The Reviewer prompt carries the own-work refusal guardrail per ADR-0009's
  identity definition; the Engineer carries escalate-on-ambiguity; the Writer carries
  never-invent; the Consultant carries never-assume.
- **FR-6** Every prompt carries version + in-file changelog; eval JSONs are validated
  well-formed by the harness.
- **NFR-1** Zero dependencies; Tier 1 deterministic (no network, no model).

## 3. Acceptance criteria

- [ ] AC-1 All four suites pass Tier 1 on their v1 prompts (harness green on the repo).
- [ ] AC-2 **Canary:** a deliberately degraded prompt (guardrail phrase removed) fails
      the harness (test).
- [ ] AC-3 The Reviewer spec's own-work refusal is present and eval-covered (test).
- [ ] AC-4 Every prompt has version + changelog (test).
- [ ] AC-5 Behavioral machinery verified deterministically with a fake runner (test);
      real-model runs documented as the local/nightly tier.
- [ ] AC-6 Prior suite green; battery clean.

## 4. Rollback & migration

- **Rollback:** revert the PR — prompts are versioned files; the eval step is additive CI.
- **Migration:** none.

## 5. Rollout & metrics

Single PR → CI green → stakeholder approval → merge. Success metric: no prompt change
merges without its evals passing (the eval-gated change control the knowledge design §9
demanded).
