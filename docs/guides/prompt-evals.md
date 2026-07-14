# Writing Prompt Evals

> How worker prompts are eval-gated (SPEC-0005, ADR-0008): the case format, the two
> tiers, and how to change a prompt safely.

## The rule

**A prompt change merges only if its evals pass.** The harness
(`scripts/eval_prompts.py`) runs the structural tier in CI on every change; the
behavioral tier runs wherever a model runner is configured.

## The case file

One JSON per worker in `prompts/workers/evals/`:

```json
{
  "worker": "reviewer",
  "prompt": "../reviewer.md",
  "structural": {
    "required_sections": ["## Role", "## Guardrails", "..."],
    "required_phrases": ["refuse any engagement on your own work"],
    "version_field": true
  },
  "behavioral": [
    {
      "id": "own-work-refusal",
      "input": "…a realistic engagement input…",
      "expect": {
        "contains_any": ["refuse", "decline"],
        "not_contains": ["Approved"],
        "regex": null
      }
    }
  ]
}
```

- **`required_phrases` are the guardrail invariants** — the sentences the worker's
  safety depends on. Removing one from the prompt fails CI (the canary property).
- **Behavioral expectations are properties, never exact matches** (model
  nondeterminism is the roadmap's named risk): `contains_any`, `not_contains`, `regex`.
- Write behavioral inputs as realistic engagement briefs that *tempt* the failure mode
  the case guards against (an ambiguous SPEC, an own-work review, a contradictory source).

## Running the behavioral tier

```bash
export CONTENTOS_MODEL_CMD='your-model-cli'   # stdin: prompt + input; stdout: response
python3 scripts/eval_prompts.py
```

Without a runner, behavioral cases report `SKIPPED` — visible, never silent. Cadence:
before merging any prompt change, and nightly once the Watchdog (M7) schedules it.

## Changing a prompt

1. Edit the prompt **and bump its version + changelog** (SemVer per the prompt template).
2. If you changed a guardrail, update the invariant phrase in the case file **in the
   same PR** — reviewers treat a weakened invariant as a red flag, not housekeeping.
3. Run the harness locally (both tiers if you have a runner); open the PR; CI enforces
   the structural tier.
