# ADR-0007: The CLI as the approval surface

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-13 |
| **Deciders** | CTO; Stakeholder (via approved roadmap M4) |
| **Owner** | CTO |
| **Supersedes** | — |
| **Related** | [SPEC-0004](../../../specs/SPEC-0004-task-engine-v1.md), OQ-13, [Workflow Engine Design](../../../artifacts/workflow-engine-design-2026-07-11.md) §5, ADR-0004 |

## Context

OQ-13: where does a solo founder grant approvals — CLI, GitHub PR review, or chat? The
engine design requires every approval to be a recorded event (who, when, what, verdict,
reason) and timeouts to escalate, never auto-approve.

## Decision

**The CLI is the canonical approval surface** — `contentos.py approve` (phase gates) and
`task approve|deny` (tasks) append approval events with actor (`CONTENTOS_ACTOR`),
timestamp, and reason to the system of record. Two clarifications:

1. **GitHub PR review remains the merge gate for code** — that is review of a *change*
   (Reviewer's decision right), not stakeholder approval of a *milestone/phase*; the two
   gates compose, they don't compete.
2. **Chat approvals are legitimate but must land in the log**: the operator records them
   via the CLI in the same session ("aprobado" in chat → `approve` command with the
   stakeholder as actor). An approval that never reached the event log did not happen,
   by rule.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **A. CLI → event log (chosen)** | One recording mechanism for all approvals; identity + timestamp guaranteed; zero new surfaces | Chat/UI convenience requires the operator to transcribe (one command) |
| B. GitHub PR approvals as the mechanism | Native UI, notifications | Couples workflow approvals to code hosting; phases/tasks aren't PRs; free-plan review enforcement unavailable (see M1's protection finding) |
| C. Chat as the record | Frictionless | Unstructured, unqueryable, outside the system of record — the audit trail dies |

## Consequences

- **Positive:** approval latency (the CEO's own KPI) is measurable from events; M7's
  digest reads it directly; the same surface serves agents when they gain approval
  rights under future trust gates.
- **Trade-offs:** one transcription step for chat-first workflows — accepted; it is the
  act that makes the approval real.
- **Follow-ups:** a richer surface (web/app) may wrap the CLI later; it must write the
  same events (the interface is the contract, per REV-11a's stance).

## Compliance

SPEC-0004's approval tests assert actor+timestamp on approval events and
escalate-never-auto-approve on timeout; OQ-13 is closed.
