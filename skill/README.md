# skill

**Purpose:** the Claude Code skill that makes ContentOS plug-and-play (ADR-0012) — it
teaches any agent to operate the framework: roles, phase loop, gates, tasks, evidence,
and the approval discipline.

## Install

`install.sh` copies it to `~/.claude/skills/contentos/` automatically when Claude Code
is detected. Manual:

```bash
mkdir -p ~/.claude/skills/contentos
cp skill/contentos/SKILL.md ~/.claude/skills/contentos/
```

Then, in any project: *"start my company with contentos"* — the agent takes it from
there.

## Conventions

- The skill is intentionally thin: it points at the framework's own prompts, guides,
  and CLI rather than duplicating them (one source of truth — when in doubt, the
  framework's current files win).
- Changes to the skill follow prompt discipline: reviewed via PR; treat wording that
  weakens a gate rule as a red flag.
