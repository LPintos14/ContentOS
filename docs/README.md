# ContentOS Engineering Handbook

The single source of truth for **how this company builds software**. Every standard,
convention, template, and process lives here or is linked from here. If a rule is not
written down in this handbook, it is not a rule.

This handbook is **documentation only**. It defines the foundation the product is built
on; it is not the product.

---

## How this handbook is organized

```
docs/
├── README.md                 ← you are here (the index)
├── foundation/               ← the standards and strategies that govern the repo
├── templates/                ← copy-paste starting points for recurring documents
└── decisions/                ← the permanent record of decisions (ADRs and CDRs)
```

---

## The 20 foundations

Every foundational topic has exactly one authoritative document.

| # | Foundation | Document |
|--:|------------|----------|
| 1 | Repository structure | [foundation/repository-structure.md](foundation/repository-structure.md) |
| 2 | Documentation strategy | [foundation/documentation-strategy.md](foundation/documentation-strategy.md) |
| 3 | Naming conventions | [foundation/naming-conventions.md](foundation/naming-conventions.md) |
| 4 | Versioning strategy | [foundation/versioning-strategy.md](foundation/versioning-strategy.md) |
| 5 | ADR template | [templates/adr-template.md](templates/adr-template.md) |
| 6 | CDR template | [templates/cdr-template.md](templates/cdr-template.md) |
| 7 | SPEC template | [templates/spec-template.md](templates/spec-template.md) |
| 8 | Prompt template | [templates/prompt-template.md](templates/prompt-template.md) |
| 9 | Project rules | [foundation/project-rules.md](foundation/project-rules.md) |
| 10 | README structure | [templates/readme-template.md](templates/readme-template.md) |
| 11 | Contributing guide | [../CONTRIBUTING.md](../CONTRIBUTING.md) |
| 12 | Changelog strategy | [foundation/changelog-strategy.md](foundation/changelog-strategy.md) · [../CHANGELOG.md](../CHANGELOG.md) |
| 13 | Folder conventions | [foundation/folder-conventions.md](foundation/folder-conventions.md) |
| 14 | Coding standards | [foundation/coding-standards.md](foundation/coding-standards.md) |
| 15 | Documentation standards | [foundation/documentation-standards.md](foundation/documentation-standards.md) |
| 16 | Review process | [foundation/review-process.md](foundation/review-process.md) |
| 17 | Branch strategy | [foundation/branch-strategy.md](foundation/branch-strategy.md) |
| 18 | Release strategy | [foundation/release-strategy.md](foundation/release-strategy.md) |
| 19 | Configuration strategy | [foundation/configuration-strategy.md](foundation/configuration-strategy.md) |
| 20 | Quality standards | [foundation/quality-standards.md](foundation/quality-standards.md) |

---

## Relationship to the ContentOS methodology

This handbook is the **Document** rung of the [methodology](../METHODOLOGY.md) made
permanent. The methodology governs *what order we work in*; the handbook governs *how we
work* at every rung. The two decision logs map to the two kinds of choice a company makes:

- **CDR — Company Decision Record:** business, strategy, product, legal, organizational.
  Fed largely by the negative phases (e.g. [Strategic Discovery](../phases/phase-minus1-strategic-discovery/)).
- **ADR — Architecture Decision Record:** technical and architectural.

---

## Precedence

When documents conflict, the more specific wins in this order:

1. Legal / compliance obligations
2. [Project rules](foundation/project-rules.md)
3. This handbook's foundation documents
4. Templates and examples
5. Convention and habit

Anything not covered here is decided by the [review process](foundation/review-process.md)
and, once decided, written back into the handbook.
