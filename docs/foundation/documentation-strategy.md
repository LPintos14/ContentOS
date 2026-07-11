# Documentation Strategy

> Foundation #2. *What* documentation exists, *where* it lives, and *why*. (For *how* to
> write it, see [documentation-standards.md](documentation-standards.md).)

## The thesis

ContentOS is a **documentation-first** company. Per the [methodology](../../METHODOLOGY.md),
we *document before we implement*. Documentation is not an afterthought or a deliverable —
it is the medium in which the company thinks.

## Docs-as-code

- All documentation lives **in the repository**, in Markdown, versioned with the code.
- There is **no external wiki**. If it matters, it is in git and reviewed like code.
- Documentation changes go through the same [review process](review-process.md) as code.
- A change to behavior that ships without its documentation update is **incomplete**.

## The four layers of documentation

| Layer | Question it answers | Lives in | Lifespan |
|-------|--------------------|----------|----------|
| **Foundation** | How do we work? | `docs/foundation/` | Long-lived; changes rarely |
| **Decisions** | Why did we choose this? | `docs/decisions/` | Permanent; append-only |
| **Specifications** | What are we building? | `specs/` | Per feature; supersedable |
| **Reference** | How do I use/run this? | `README.md` files, code docs | Tracks the code |

## Ownership

- Every document has an **owner** (a role, not just a person) recorded in its front matter
  or header.
- The owner is accountable for keeping it accurate. Stale docs are bugs.
- Unowned documentation is deleted or adopted — never left to rot.

## Lifecycle

```
draft → reviewed → active → (superseded | deprecated | archived)
```

- **Decisions are append-only:** never edit a decided ADR/CDR; supersede it with a new one.
- **Specs are supersedable:** mark the old one `Superseded by SPEC-XXXX` and link forward.
- **Foundation docs are living:** edited in place, with history preserved in git.

## What must always exist

- A root `README.md` following the [README template](../templates/readme-template.md).
- A `README.md` in every top-level directory.
- An ADR for every architectural decision; a CDR for every company decision.
- A SPEC for every feature before it is implemented.
- An up-to-date `CHANGELOG.md`.

## Anti-patterns

- Documentation that describes intentions the code does not fulfill.
- Knowledge that lives only in chat, tickets, or someone's head.
- "We'll document it later." Later is the Implement rung documenting the Design rung — too late.
