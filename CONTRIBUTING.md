# Contributing to ContentOS

> Foundation #11. How to contribute — whether you are a human engineer or an AI agent.
> Contribution to ContentOS is governed by the [Engineering Handbook](docs/README.md); this
> guide is the entry point to it.

## Before you start

1. Read the [project rules](docs/foundation/project-rules.md) — the non-negotiables.
2. Understand the [methodology](METHODOLOGY.md). Never skip a rung.
3. Know which kind of change you are making — it determines the required document:

   | You are… | You first need… |
   |----------|-----------------|
   | Building a feature | An approved [SPEC](docs/templates/spec-template.md) |
   | Making a technical/architecture choice | An [ADR](docs/templates/adr-template.md) |
   | Making a business/company choice | A [CDR](docs/templates/cdr-template.md) |
   | Writing/altering an AI prompt | A [prompt spec](docs/templates/prompt-template.md) |
   | Improving docs or standards | Just a PR to the relevant doc |

## The workflow

1. **Sync & branch.** Branch from `main` following
   [branch-strategy.md](docs/foundation/branch-strategy.md):
   `<type>/<ticket-or-slug>`.
2. **Document first.** Ensure the governing SPEC/ADR/CDR exists and is approved before
   implementing. *Document before implementing.*
3. **Make the change.** Follow [coding standards](docs/foundation/coding-standards.md) and
   [documentation standards](docs/foundation/documentation-standards.md).
4. **Update the record.** Amend [`CHANGELOG.md`](CHANGELOG.md) and any affected docs **in
   the same change** ([changelog strategy](docs/foundation/changelog-strategy.md)).
5. **Meet the bar.** Pass every [quality gate](docs/foundation/quality-standards.md)
   locally before pushing.
6. **Open a PR.** State *what*, *why*, and *how to verify*; link the SPEC/ADR/CDR/issue.
7. **Get it reviewed.** Follow the [review process](docs/foundation/review-process.md). No
   self-approval.
8. **Squash-merge** and delete the branch.

## Commit messages

[Conventional Commits](docs/foundation/naming-conventions.md#git):
`type(scope): summary`. Commit types drive
[versioning](docs/foundation/versioning-strategy.md) and the changelog.

## Definition of Done

See [quality-standards.md](docs/foundation/quality-standards.md#definition-of-done). In
short: meets its SPEC, passes every gate, is documented, and is reviewed.

## Conduct

Critique changes, not people. Assume competence and good intent. Disagreements resolve
through discussion and, when architectural, through an ADR.
