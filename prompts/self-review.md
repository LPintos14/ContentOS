# Self-Review Gate

> Run **after every build phase (1 onward)**, *before* advancing to the next. It is not advice —
> it is a hard gate. The [orchestrator](../orchestrator/README.md) will not let a phase with
> `self_review: true` advance until every check below is satisfied.

| Field | Value |
|-------|-------|
| **ID** | `PROMPT-gate-self-review` |
| **Version** | `2.0.1` |
| **Owner** | Architecture |
| **Status** | Active |
| **Applies to** | All build phases (1 onward; any phase with `self_review: true`) |
| **Related** | [master-prompt.md](master-prompt.md), [quality-standards.md](../docs/foundation/quality-standards.md) |

---

## Prompt — run verbatim after the phase

Review your previous work as if you were the **Chief Architect of a large software
company**.

Critically evaluate **every design decision**.

Identify:

- Missing documentation
- Missing abstractions
- Weak architecture
- Unnecessary complexity
- Poor modularization
- Scalability risks
- Security concerns
- Performance bottlenecks
- Missing standards
- Inconsistent naming
- Missing diagrams
- Missing workflows
- Missing specifications
- Missing templates
- Missing governance
- Poor separation of concerns

**Challenge every assumption.**

If there is a better design, **propose it**.

**Update the documentation accordingly.**

**Do not continue to the next phase until this phase reaches production quality.**

---

## The review loop

Unlike a static checklist, this gate is a **loop**: findings feed back into the phase's
own output before advancing.

```
   phase output
        ▼
   apply the 16 lenses ── challenge every assumption
        ▼
   findings? ──yes──▶ propose the better design ──▶ update the docs ──▶ re-review
        │no
        ▼
   production quality reached ──▶ gate satisfied ──▶ advance
```

## The gate checklist

The phase may advance only when every item is true. These IDs are what the orchestrator
tracks (`python contentos.py check <id>`).

| Check ID | The work confirms that… |
|----------|-------------------------|
| `sr-critical-evaluation` | Every design decision of the phase was critically evaluated. |
| `sr-lenses-applied` | All 16 lenses above were applied; each finding (or clean pass) is recorded. |
| `sr-assumptions-challenged` | Every assumption was challenged, not just restated. |
| `sr-better-design-proposed` | Wherever a better design exists, it was proposed — and adopted or explicitly deferred with a reason. |
| `sr-docs-updated` | Documentation was updated to reflect everything the review changed. |
| `sr-production-quality` | The phase output reaches production quality; nothing advances on a promise to fix later. |

## How to run it

1. Complete the phase's own exit criteria.
2. Run the prompt above against the phase output, as many loops as needed.
3. Mark each satisfied check in the orchestrator.
4. Get approval, then `advance`. The gate blocks until all checks pass.

> If a check *cannot* honestly be satisfied, the phase is not done. Fix the work or record
> an explicit, reviewed exception ([quality-standards.md](../docs/foundation/quality-standards.md#escalation))
> — never wave it through.

## Relationship to the master prompt

The [master prompt](master-prompt.md)'s nine priorities and standing directives remain in
force *while working*; this gate is the **after-the-work audit** that the result deserves
to ship. The 16 lenses subsume the directives (e.g. "poor separation of concerns" covers
single responsibility; "missing governance" covers undocumented decisions).

## Changelog

- `2.0.1` — scope wording updated from "phases 1–8" to all build phases (Phase 9, the
  Final Audit, also runs under this gate); no check changes.
- `2.0.0` — replaced the synthesized priorities-based checklist with the canonical
  16-lens Chief Architect self-review, including the propose-better-design and
  update-docs loop and the production-quality bar. Check IDs changed accordingly.
- `1.0.0` — initial self-review gate (derived from the master prompt's directives).
