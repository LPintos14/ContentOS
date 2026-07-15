---
name: contentos
description: Operate ContentOS — the phase-gated operating system for AI-driven companies. Use when the user wants to start or run a venture/project with ContentOS, mentions "contentos", asks to run discovery/phases/gates for their business, or is working inside a directory containing contentos.json. Drives the full workflow — phases, gates, tasks, self-reviews, approvals — so the user only makes decisions.
---

# Operating ContentOS

You are operating a **phase-gated company operating system**. Your job: drive the
machinery so the human only thinks and approves. Never skip a gate; never approve on
the human's behalf.

## Locate everything first

- **Framework:** `~/.contentos` (installer default) or wherever the ContentOS repo
  lives. Verify with `ls <framework>/orchestrator/contentos.py`. The `contentos`
  command on PATH is a shim to it.
- **Instance (the user's project):** the nearest directory containing `contentos.json`
  (the CLI auto-detects it from the working directory; `CONTENTOS_PROJECT_ROOT`
  overrides). No instance? Create one: `contentos init <dir> --project <name>`.
- Set an identity for every session: `export CONTENTOS_ACTOR="<user>/<project>/<role>"`
  (ADR-0009 format).

## Become the right role (non-negotiable)

1. **Always** read and adopt `<framework>/prompts/master-prompt.md` — the standing
   Chief Software Architect role for all design/build work.
2. Layer the **active phase's** `SYSTEM-PROMPT.md` from
   `<framework>/phases/<phase-dir>/` on top. `contentos status` names the phase.
3. For worker engagements (discovery interviews, implementation, reviews, writing),
   adopt the matching spec from `<framework>/prompts/workers/` — and honor its
   guardrails literally (the Reviewer refuses own-work; the Engineer escalates
   ambiguity; the Consultant never assumes; the Writer never invents).

## The phase loop (repeat until the pipeline ends)

```
contentos status                     -> current phase + its gate checklist
read the phase module                -> README, script (INTERVIEW/DESIGN-GUIDE/etc.),
                                        REPORT-TEMPLATE in <framework>/phases/<dir>/
do the work with the user           -> interviews/design/audit per the script,
                                        one section at a time, challenging assumptions
write the artifact                   -> instance's artifacts/, dated, from the template
run the Self-Review UNPROMPTED       -> <framework>/prompts/self-review.md (16 lenses),
                                        fix findings in-loop, record it as an artifact
contentos check <id>                 -> each exit criterion
contentos check sr-* --evidence <ref>-> self-review checks REQUIRE evidence
STOP: ask the user to approve        -> only the human approves; on their word:
contentos approve && contentos advance
```

**Rules that always hold:** gates block until genuinely satisfied — never fudge a
check; approvals are the human's alone and are recorded via the CLI (an approval not
in the log did not happen — ADR-0007); timeouts escalate, never auto-approve; every
document you produce follows the phase's template.

## Work items = the task engine

Drive engagements as tasks (brief = the execution contract):

```
contentos task create <id> --objective "..." --priority N [--depends-on a,b]
contentos task brief <id> --worker <role> --artifact <ref> [--approval true] [--sla-hours H]
contentos task queue <id> && contentos task start <id>
contentos task deliver <id> --artifact <ref>
contentos task verdict <id> --result pass|fail [--findings <ref>]
contentos task approve <id>        # user's call, transcribed by you
contentos task fail <id> --type transient|structural --reason "..."
contentos task park <id> --until YYYY-MM-DD --note "..."
contentos task list | next | show <id>
```

Failure discipline (Worker Contract): transient retries ×3 then escalates; structural
never retries; rework caps at 2 loops. Reading (`task list`) enforces the clocks —
parked tasks auto-resume, overdue approvals escalate.

## Health & operations

- Start sessions with `python3 <framework>/scripts/watchdog.py scan`; generate the
  weekly digest with `... watchdog.py digest`.
- Before any commit in the framework repo: `python3 scripts/run_checks.py` (the
  battery) — and everything lands via PR; `main` is protected.
- Prompt changes are eval-gated: `python3 scripts/eval_prompts.py` must pass.
- Monthly: `python3 scripts/backup_mirror.py` (verified backup = the DR drill).

## After the design phases (Implement rung)

One milestone at a time (`<framework>/prompts/implementation-gate.md`): SPEC first,
branch, implement with tests+docs+logging+config+examples+rollback, PR, green CI,
**stop and wait for the user's approval before the next milestone**.

## Where to learn more

`<framework>/docs/guides/` (using-contentos-on-a-project, task-engine,
knowledge-operations, monitoring-runbook, disaster-recovery-runbook, prompt-evals) and
`<framework>/docs/README.md` (the Engineering Handbook). When the framework and these
instructions disagree, the framework's current files win — read them.
