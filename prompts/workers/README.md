# Worker Prompts

**Purpose:** the four workers' production prompt specs (SPEC-0005 / M5), derived from
the approved [Worker System Design](../../artifacts/worker-system-design-2026-07-11.md)
§4. Prompts are eval-gated: a change merges only if
[`scripts/eval_prompts.py`](../../scripts/eval_prompts.py) passes (ADR-0008).

| Prompt | Version | Single responsibility |
|--------|---------|----------------------|
| [discovery-consultant.md](discovery-consultant.md) | 1.0.0 | Produce the Strategic Discovery Report for one engagement |
| [engineer.md](engineer.md) | 1.0.0 | Turn one approved SPEC into a gate-passing change |
| [reviewer.md](reviewer.md) | 1.0.0 | Judge the merge-worthiness of one change |
| [technical-writer.md](technical-writer.md) | 1.0.0 | Bring one document to publication quality |

## Conventions

- Every prompt follows the [prompt template](../../docs/templates/prompt-template.md):
  versioned, changelogged, with an output contract and guardrails.
- Eval cases live in [`evals/`](evals/) — runner-agnostic JSON (structural invariants +
  behavioral golden tasks with property expectations).
- Workers run under the [Worker Contract](../../artifacts/worker-system-design-2026-07-11.md):
  stateless, engagement-scoped, idempotent, failure-typed. The brief is the execution
  contract (task engine, SPEC-0004); context is budgeted per ADR-0010; identity per
  ADR-0009.
