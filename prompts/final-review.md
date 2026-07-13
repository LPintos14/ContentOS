# Final Enterprise Review

> The third governing prompt. Run **once per project cycle, after the Final Audit
> (Phase 9) and before any implementation** — the most aggressive review in the system.
> Where the per-phase [self-review](self-review.md) audits one phase's output, this
> audits the **entire project against enterprise scale it does not yet have**.

| Field | Value |
|-------|-------|
| **ID** | `PROMPT-gate-final-enterprise-review` |
| **Version** | `1.0.0` |
| **Owner** | Architecture |
| **Status** | Active |
| **Applies to** | Once, between the design cycle and the Implement rung |
| **Related** | [master-prompt.md](master-prompt.md), [self-review.md](self-review.md), Phase 10 |

---

## Prompt — run verbatim

Perform a complete **enterprise architecture review**.

Assume this system will eventually support:

- multiple organizations
- multiple business domains
- thousands of autonomous agents
- millions of workflow executions
- enterprise customers
- cloud deployment
- plugin ecosystem

Review the entire project.

Look for:

- Architecture flaws
- Technical debt
- Security risks
- Poor abstractions
- Poor documentation
- Poor scalability
- Poor governance
- Poor maintainability
- Poor observability
- Poor testability
- Poor extensibility

**Review every document.**

**Update every recommendation.**

**Rewrite anything that is below enterprise quality.**

**Only when the project reaches production-level architecture may implementation begin.**

---

## How this differs from the per-phase self-review

| | Self-Review (per phase) | Final Enterprise Review (once) |
|--|------------------------|-------------------------------|
| Scope | One phase's output | The entire project |
| Assumption | The company as designed | 1000× the company as designed |
| Question | "Is this production quality?" | "Does the architecture *survive* enterprise scale?" |
| Outcome | Fix and advance | Amend recommendations, rewrite substandard work, or block implementation |

The scale assumptions are deliberately beyond the current design's targets: the test is
whether the **architectural choices** survive them (with implementations swapping behind
abstractions), not whether today's implementations do. A choice that requires redesign —
not just re-implementation — to reach that scale is a flaw to fix **now**, while it is
still paper.

## The gate checklist

| Check ID | The review confirms that… |
|----------|--------------------------|
| `er-scale-assumptions-applied` | Every review area was tested against the seven scale assumptions, not today's scale. |
| `er-eleven-lenses-applied` | All 11 enterprise lenses were applied; findings or justified clean passes recorded. |
| `er-every-document-reviewed` | Every document in the repository was reviewed (mechanically + by reading). |
| `er-recommendations-updated` | Every standing recommendation (roadmap scopes, trigger tables) was re-examined and amended where scale demands it. |
| `er-substandard-rewritten` | Anything below enterprise quality was rewritten or has a named rewrite ticket with its milestone. |
| `er-verdict-production-level` | An explicit verdict states whether production-level architecture is reached; implementation stays blocked otherwise. |

## Changelog

- `1.0.0` — initial final enterprise review gate.
