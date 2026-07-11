# Prompt Template

> **Prompt specification.** ContentOS is AI-driven: prompts are production artifacts and
> are versioned, reviewed, and tested like code. Use this template for any prompt that
> drives an agent, phase, or automated task. Store phase prompts in the phase folder;
> store shared/product prompts under `prompts/` (created when needed).

| Field | Value |
|-------|-------|
| **ID** | `PROMPT-<area>-<name>` |
| **Version** | `MAJOR.MINOR.PATCH` |
| **Owner** | `<accountable role>` |
| **Status** | `Draft` \| `Active` \| `Deprecated` |
| **Model target** | `<model family/assumptions>` |
| **Related** | `<SPEC-NNNN, phase, ADR>` |

## Purpose

One line: what job this prompt does and when it runs.

## Role / system instructions

The identity and standing rules the model operates under. Be explicit about what it must
**never** do. (See the [Phase -1 system prompt](../../phases/phase-minus1-strategic-discovery/SYSTEM-PROMPT.md)
for a worked example.)

## Inputs

| Input | Type | Description | Required |
|-------|------|-------------|:-------:|
| `<name>` | … | … | ✓/✗ |

## Instructions

The task, as ordered, unambiguous steps. State constraints and priorities. Prefer
positive instructions ("do X") plus explicit prohibitions.

## Output contract

The exact expected output: format, schema, length, tone. If structured, give the schema.
A prompt whose output isn't specified can't be tested.

## Guardrails

- What the model must refuse or escalate.
- Safety, privacy, and scope boundaries.
- Fallback behavior when inputs are missing or invalid (ask, don't assume).

## Evaluation

How we know this prompt works: example inputs → expected outputs, and the checks that gate
a change to it. Prompts change through the [review process](../foundation/review-process.md).

## Changelog

- `1.0.0` — initial version.
