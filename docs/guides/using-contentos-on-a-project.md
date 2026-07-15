# Using ContentOS on a Project

> The front-door guide: how to run the framework against a real project — from empty
> directory to gated, phase-by-phase progress. (SPEC-0003 / milestone M3.)

## 0. Install (once)

```bash
curl -fsSL https://raw.githubusercontent.com/LPintos14/ContentOS/main/install.sh | sh
```

Framework → `~/.contentos`; `contentos` command → your PATH; the Claude Code skill →
`~/.claude/skills/` (ADR-0012). Re-running upgrades the framework; your instances keep
their pins.

## 1. Create the instance

One framework checkout serves any number of projects. Each project is an **instance** —
its own repository holding its manifest, event log, artifacts, and nothing else:

```bash
contentos init ~/projects/acme-contentos --project acme
cd ~/projects/acme-contentos
```

The CLI finds your instance from the working directory (nearest `contentos.json`);
`CONTENTOS_PROJECT_ROOT` overrides when you need to point elsewhere.

`init` creates:

```
acme-contentos/
├── contentos.json     project name + the framework version you're pinned to (ADR-0005)
├── logs/events/       this project's append-only workflow history (commit it)
├── artifacts/         this project's phase deliverables
├── .gitignore         (the derived .state.json cache stays out of git)
└── README.md
```

Add a remote and push — the instance repo is the project's memory.

## 2. Run the pipeline

With `CONTENTOS_PROJECT_ROOT` set, every command operates on your instance:

```bash
python3 <framework>/orchestrator/contentos.py status     # Phase -1 gate, fresh
```

Work each phase per its module under `<framework>/phases/`: load the
[master prompt](../../prompts/master-prompt.md), layer the phase's `SYSTEM-PROMPT.md`,
run its script, produce its artifact into your instance's `artifacts/`. Then:

```bash
python3 .../contentos.py check <criterion-id>
python3 .../contentos.py check sr-lenses-applied --evidence artifacts/self-review-....md
python3 .../contentos.py approve      # stakeholder sign-off
python3 .../contentos.py advance      # only passes if the gate is genuinely satisfied
```

Every command is an event in `logs/events/` — actor, timestamp, cause, evidence.
Your project's history is replayable and auditable from day one.

## 3. Upgrade the framework

Instances pin the framework version they were created against. When the framework moves,
`status` warns:

```
WARNING: instance pins framework a1b2c3d but e4f5g6h is running — review and bump the pin
```

To upgrade: read the framework's `CHANGELOG.md`, then bump `framework_pin` in
`contentos.json` in a reviewed instance commit. Warnings are advisory — the enforcement
point for breaking changes is the manifest schema's MAJOR version (ADR-0005).

## 4. Rules that always hold

- **The gate is the law.** `advance` refuses until criteria + self-review (with
  evidence) + approval are satisfied. No rung skips.
- **The log wins.** Never hand-edit state; corrections are new events.
- **One instance per project; instances never share state.**
