# Repository Structure

> Foundation #1. The canonical top-level layout of the ContentOS monorepo and the rules
> that keep it navigable as it grows to enterprise scale.

## Principles

1. **Predictable over clever.** A newcomer should guess where a thing lives and be right.
2. **Docs and decisions are first-class**, versioned alongside code, never in a wiki.
3. **The methodology is visible in the tree.** Phases, artifacts, and governance each
   have a home.
4. **One purpose per directory.** If a folder needs "and" to describe it, split it.

## Canonical top-level layout

```
ContentOS/
├── README.md                 Project entry point (see readme-template.md)
├── contentos.json            Instance manifest — this repo is instance #0 (SPEC-0003)
├── install.sh                The installer: framework home + PATH shim + skill (ADR-0012)
│
├── skill/                    The Claude Code skill — the plug-and-play surface (ADR-0012)
├── CONTRIBUTING.md           How to contribute
├── CHANGELOG.md              Human-facing history of notable changes
├── METHODOLOGY.md            The governing methodology (the ladder)
│
├── docs/                     The Engineering Handbook (this documentation set)
│   ├── foundation/           Standards & strategies (the 20 foundations)
│   ├── templates/            Reusable document templates (ADR, CDR, SPEC, prompt, README)
│   └── decisions/            Permanent decision log
│       ├── adr/              Architecture Decision Records
│       └── cdr/              Company Decision Records
│
├── phases/                   The ContentOS methodology phases, in order
│   └── phase-*/              One self-contained phase (prompts, script, template, manifest)
│
├── prompts/                  Governing prompts that span all phases (master prompt, self-review)
│
├── orchestrator/             The pipeline runner and manifests
│
├── logs/                     Append-only event streams — the orchestrator's system of
│                             record (ADR-0004). Committed.
│
├── artifacts/                Generated phase deliverables (reports, specs) per project
│
├── specs/                    Approved specifications (from spec-template.md)
│
├── src/                      Product source code (created when the Implement rung begins)
│
├── tests/                    Automated tests, mirroring src/
│
├── config/                   Configuration (see configuration-strategy.md)
│
└── scripts/                  Developer & operational tooling
```

> `src/`, `tests/`, and `config/` are declared here but stay empty until the methodology
> reaches the **Implement** rung. Structure is documented before it is populated.

## Rules

- **No orphan files at the root.** The root holds only the files listed above.
- **No deep nesting without reason.** Prefer ≤ 4 levels; justify a 5th in the folder's README.
- **Every top-level directory has a `README.md`** explaining its purpose and conventions.
- **Generated content goes in `artifacts/`,** never mixed with authored source.
- **Cross-references use repo-relative links,** so the tree survives being moved or cloned.

## Adding a new top-level directory

A new root directory is an architectural decision. It requires an
[ADR](../decisions/adr/) and an update to this document in the same change.
