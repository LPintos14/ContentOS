# ADR-0012: Distribution — installer script + Claude Code skill

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-14 |
| **Deciders** | CTO; Stakeholder ("construyamos el script instalable, y también empaquetémoslo como skill completa") |
| **Owner** | CTO |
| **Supersedes** | — |
| **Related** | REV-10/ADR-0005 (framework/instance + pinning), ADR-0003 (platform), CDR-0001 (public), [Using ContentOS on a project](../../guides/using-contentos-on-a-project.md) |

## Context

ContentOS is public and operational, but adoption is "clone and drive": users must clone
the repo, know the CLI paths, export environment variables, and — hardest — know to load
the governing prompts into their AI agent and drive the phase loop manually. The
stakeholder wants plug-and-play packaging.

## Decision

Two distribution layers, shipped together:

1. **`install.sh` (root):** installs the framework to `~/.contentos` (or
   `$CONTENTOS_HOME`), places a `contentos` shim on the PATH, and — when Claude Code is
   detected — installs the skill (below) into `~/.claude/skills/`. Upgrades =
   `git pull --ff-only` of the framework home; instances keep their declared pins
   (ADR-0005).
2. **The Claude Code skill (`skill/contentos/SKILL.md`):** teaches any agent to operate
   ContentOS the way it was designed to be operated — load the master prompt, layer the
   active phase's role, drive the orchestrator and task engine, run the self-review
   unprompted, require evidence, and stop at stakeholder approvals. The skill is the
   plug-and-play surface: **the product is an agent operating system, so its native
   package is agent instructions.**
3. **CLI ergonomics:** the orchestrator auto-detects the instance by walking up from
   the working directory to the nearest `contentos.json` (env var still wins) — so
   `cd my-project && contentos status` works with no exports.

**Deferred with triggers:** pip/PyPI packaging (trigger: first non-Claude-Code user
cohort); a web UI (trigger: first non-technical stakeholder). **Rejected:** GitHub
template repository — it copies the framework per user, recreating the drift REV-10
exists to prevent.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **A. Installer + skill + cwd detection (chosen)** | True plug-and-play for the actual user (agent-driven founders); zero deps; pinning preserved | Two artifacts to maintain — both thin |
| B. pip package | Standard | Wrong first audience; the CLI is not the product's face, the agent is |
| C. Template repo | One click | Framework copied per user → unupgradeable drift |

## Consequences

- **Positive:** three-command onboarding (`curl … | sh` → `contentos init` → talk to
  your agent); the skill encodes the operating discipline so gates survive new users.
- **Trade-offs:** `curl | sh` trust concerns — mitigated: the script is short, readable,
  and pinned to the public repo (CDR-0001).
- **Follow-ups:** release `v0.1.0` tagged at merge; pip trigger row joins the growth plan.

## Compliance

`install.sh` is tested end-to-end in the suite (local-clone mode); the skill ships in
the repo and via the installer; the cwd-detection behavior is covered by instance tests.
