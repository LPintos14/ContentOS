# ContentOS

A reusable, project-agnostic operating system for building AI-driven companies and
products. ContentOS is not a codebase — it is a **method**. It takes any new venture
from *"we have an idea"* to *"we have an autonomous, self-running operation"* through a
fixed sequence of phases, each of which is a self-contained, reusable module.

The goal is a workflow that, once configured for a project, **runs itself**.

---

## The Governing Philosophy

Every phase of ContentOS obeys one ladder. You may never skip a rung.

```
Think      before  designing.
Design     before  documenting.
Document   before  implementing.
Implement  before  optimizing.
Optimize   before  scaling.
Scale      before  automating.
Automate   before  autonomizing.
```

This is the official methodology of ContentOS. A phase is only "done" when its rung is
genuinely satisfied — not when it has been performed as a ritual. See
[`METHODOLOGY.md`](METHODOLOGY.md) for the full doctrine.

---

## Phase Map

ContentOS is numbered from **-1** deliberately. The negative phases happen *before* any
software exists — they are about understanding and design, not building. Phase 0 onward
is where artifacts start to appear.

| Phase | Name | Rung | Output |
|------:|------|------|--------|
| **-1** | [Strategic Discovery](phases/phase-minus1-strategic-discovery/) | Think | Strategic Discovery Report |
| **0** | Repository Foundation *(one-time, already done)* | Document | The [Engineering Handbook](docs/README.md) |
| **1** | [Architecture Review](phases/phase-1-architecture-review/) | Design | Architecture Review Report |
| **2** | [Organization Design](phases/phase-2-organization-design/) | Design | Organization Design Document |
| **3** | [Executive & Management Layer](phases/phase-3-executive-management/) | Design | Executive & Management Design |
| **4** | [Worker System](phases/phase-4-worker-system/) | Design | Worker System Design |
| **5** | [Workflow Engine](phases/phase-5-workflow-engine/) | Design | Workflow Engine Design |
| **6** | [Knowledge System](phases/phase-6-knowledge-system/) | Design | Knowledge System Design |
| **7** | [Infrastructure](phases/phase-7-infrastructure/) | Design | Infrastructure Design |
| **8** | [Roadmap](phases/phase-8-roadmap/) | Document | Implementation Roadmap |
| **9** | [Final Audit](phases/phase-9-final-audit/) | Document | Final Audit Report |
| **10** | [Enterprise Readiness Review](phases/phase-10-enterprise-review/) | Document | Enterprise Architecture Review |
| … | *(the Implement rung begins here: milestones become SPECs, M1 first)* | … | … |

Each phase lives in `phases/<phase-folder>/` and is fully self-contained:

```
phases/phase-minus1-strategic-discovery/
├── README.md            How to run this phase
├── SYSTEM-PROMPT.md     The role/instructions the AI operates under
├── INTERVIEW.md         The structured discovery script
├── REPORT-TEMPLATE.md   The deliverable format
└── phase.json           Machine-readable manifest (read by the orchestrator)
```

The [`orchestrator/`](orchestrator/) drives the pipeline: it tracks which phase a
project is in and enforces each phase's exit gate so no rung gets skipped.

---

## Quick Start

```bash
curl -fsSL https://raw.githubusercontent.com/LPintos14/ContentOS/main/install.sh | sh
contentos init my-venture && cd my-venture
contentos status        # Phase -1 awaits: understand the business before anything else
```

The installer puts the framework in `~/.contentos`, a `contentos` command on your PATH,
and — if you use Claude Code — the **ContentOS skill**, so your AI agent already knows
how to run the whole system: it adopts the governing roles, drives the phases and
gates, runs the self-reviews, and stops at every decision that is yours. You think and
approve; the machinery does the rest. Full walkthrough:
[Using ContentOS on a project](docs/guides/using-contentos-on-a-project.md).

One framework serves any number of project instances (this repo itself is instance #0);
instances pin a framework version and upgrade deliberately (ADR-0005).

## How to Use ContentOS

1. Start at the lowest-numbered phase. Do not skip.
2. Load that phase's `SYSTEM-PROMPT.md` as the operating instructions.
3. Run the phase to completion — its README defines the exit criteria.
4. The phase produces a versioned artifact that becomes the **input** to the next phase.
5. Only advance when the current rung of the ladder is truly satisfied.

> **Rule:** No phase begins until the previous phase's artifact exists and is approved.

---

## Documentation

How this company builds software is defined in the
[**Engineering Handbook**](docs/README.md) — 20 foundational standards, reusable templates
(ADR, CDR, SPEC, prompt, README), and an append-only [decision log](docs/decisions/). The
[repository structure](docs/foundation/repository-structure.md) explains the top-level tree.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). All changes are documented first, reviewed, and
must meet the [quality standards](docs/foundation/quality-standards.md). Start from the
[project rules](docs/foundation/project-rules.md).

## Versioning & Changelog

ContentOS follows [Semantic Versioning](docs/foundation/versioning-strategy.md). Notable
changes are recorded in [CHANGELOG.md](CHANGELOG.md).

## License

Source-available, all rights reserved — see [LICENSE](LICENSE) and
[CDR-0001](docs/decisions/cdr/0001-public-source-available-posture.md). Viewing and
evaluation permitted; use or distribution requires written consent.
