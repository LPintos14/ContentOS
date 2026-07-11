# Self-Review Gate

> Run **after every build phase (1–8)**, *before* advancing to the next. It is not advice —
> it is a hard gate. The [orchestrator](../orchestrator/README.md) will not let a phase with
> `self_review: true` advance until every check below is satisfied.

| Field | Value |
|-------|-------|
| **ID** | `PROMPT-gate-self-review` |
| **Version** | `1.0.0` |
| **Owner** | Architecture |
| **Status** | Active |
| **Applies to** | Phases 1–8 (Design → Autonomize) |
| **Related** | [master-prompt.md](master-prompt.md), [quality-standards.md](../docs/foundation/quality-standards.md) |

---

## Prompt — run verbatim after the phase

> Review the work you just produced against the following, as the Chief Software Architect.

Your priorities are, in order:

1. **Scalability**
2. **Modularity**
3. **Reusability**
4. **Maintainability**
5. **Security**
6. **Automation**
7. **Documentation**
8. **Observability**
9. **Testability**

Always optimize for **long-term sustainability** rather than implementation speed.

Whenever information is missing, **ask questions or explicitly state assumptions**.

- Every important decision must be **documented**.
- Every component must have a **single responsibility**.
- Every workflow must be **observable**.
- Every automation must support **retries**.
- Every integration must be **abstracted**.
- Every module must be **independently testable**.

**Think like the CTO of a company, not like a coding assistant.**

---

## The gate checklist

The phase may advance only when every item is true. These IDs are the ones the orchestrator
tracks (`python contentos.py check <id>`).

| Check ID | The work confirms that… |
|----------|-------------------------|
| `sr-priorities` | The 9 priorities were honored, in order, over implementation speed. |
| `sr-sustainability` | Choices favor long-term sustainability, not short-term speed. |
| `sr-assumptions` | Missing information was asked about or assumptions were explicitly stated. |
| `sr-decisions-documented` | Every important decision is recorded as an ADR or CDR. |
| `sr-single-responsibility` | Every component has a single responsibility. |
| `sr-observable` | Every workflow is observable. |
| `sr-retries` | Every automation supports retries. |
| `sr-abstracted` | Every integration is abstracted behind a boundary. |
| `sr-testable` | Every module is independently testable. |

## How to run it

1. Complete the phase's own exit criteria.
2. Run this self-review prompt against the phase output.
3. Mark each satisfied check on the phase in the orchestrator.
4. Get approval, then `advance`. The gate blocks until all self-review checks pass.

> If a check *cannot* honestly be satisfied, the phase is not done. Fix the work or record
> an explicit, reviewed exception ([quality-standards.md](../docs/foundation/quality-standards.md#escalation))
> — never wave it through.

## Changelog

- `1.0.0` — initial self-review gate.
