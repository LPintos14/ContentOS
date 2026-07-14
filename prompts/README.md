# Governing Prompts

**Purpose:** the cross-cutting prompts that govern how ContentOS operates across *all*
phases. Unlike a phase's `SYSTEM-PROMPT.md` (which is scoped to one phase), these apply to
the whole workflow.

Prompts are production artifacts: versioned, reviewed, and tested per the
[prompt template](../docs/templates/prompt-template.md) and the
[review process](../docs/foundation/review-process.md).

## Contents

| Prompt | Role |
|--------|------|
| [master-prompt.md](master-prompt.md) | The **Chief Software Architect** identity loaded for every design and build phase. The standing constitution for how the AI thinks. |
| [self-review.md](self-review.md) | The **Self-Review gate** run after every build phase *before* advancing. Enforced by the [orchestrator](../orchestrator/README.md). |
| [final-review.md](final-review.md) | The **Final Enterprise Review** — run once, after the Final Audit and before implementation, at 1000× scale assumptions. |
| [implementation-gate.md](implementation-gate.md) | The **Implementation Gate** — in force for the whole Implement rung: one milestone at a time, ten completeness checks, approval before the next. |
| [workers/](workers/README.md) | The four **worker prompts** (SPEC-0005) — versioned, eval-gated per [ADR-0008](../docs/decisions/adr/0008-two-tier-eval-harness.md); cases in `workers/evals/`. |

## How they fit together

```
        master-prompt.md  ── loaded once, governs the whole run
                │
                ▼
   ┌─────────────────────────────┐
   │  Run a phase (its own role)  │
   └───────────────┬─────────────┘
                   ▼
        self-review.md  ── run after every build phase, as a hard gate
                   ▼
        advance only if the review passes
```
