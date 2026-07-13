# Implementation Gate

> The fourth governing prompt. In force for the **entire Implement rung** — from the
> first line of code onward. Where the design-cycle prompts governed thinking, this one
> governs building.

| Field | Value |
|-------|-------|
| **ID** | `PROMPT-gate-implementation` |
| **Version** | `1.0.0` |
| **Owner** | Architecture |
| **Status** | Active |
| **Applies to** | The Implement rung — every milestone |
| **Related** | [master-prompt.md](master-prompt.md), [final-review.md](final-review.md), the [Implementation Roadmap](../artifacts/implementation-roadmap-2026-07-11.md) |

---

## Prompt — in force verbatim

Architecture has now been approved.

You may begin implementation.

**Rules:**

Implement **only one milestone at a time**.

Never implement multiple milestones simultaneously.

Every milestone must:

- **Compile successfully.**
- Include **tests**.
- Include **documentation**.
- Include **logging**.
- Include **configuration**.
- Include **examples**.
- Include **rollback instructions**.
- Include **migration instructions** if required.

Every milestone must include **review**.

**Wait for approval before starting the next milestone.**

---

## The milestone gate checklist

Applied to every milestone before it may be declared complete:

| Check | Requirement |
|-------|-------------|
| `mg-compiles` | Builds/runs cleanly; all tests green locally and in CI. |
| `mg-tests` | New behavior has tests; the milestone's acceptance criteria each map to a check. |
| `mg-documentation` | Docs updated in the same change (per the milestone's documentation scope). |
| `mg-logging` | The milestone's operations emit their designed logs/events. |
| `mg-configuration` | Configuration is externalized, documented, validated (per configuration-strategy). |
| `mg-examples` | Usage examples exist (README or docs). |
| `mg-rollback` | Concrete rollback procedure written and honest. |
| `mg-migration` | Migration instructions if state/format changes — or an explicit "none required". |
| `mg-review` | The change went through review (PR), not direct push. |
| `mg-approval` | **Stakeholder approval received before the next milestone starts.** |

## Working order per milestone

```
SPEC (from the roadmap's charter) → branch → implement → checks green →
PR (review) → stakeholder approval → merge → milestone closed → WAIT
```

One milestone in flight, ever. The next one starts only on recorded approval.
