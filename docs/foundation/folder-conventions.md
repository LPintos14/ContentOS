# Folder Conventions

> Foundation #13. How directories are organized, documented, and grown. Complements
> [repository-structure.md](repository-structure.md) (the top-level tree) and
> [naming-conventions.md](naming-conventions.md) (how folders are named).

## Every folder earns its place

- A folder exists to group things that **change together** or are **used together**.
- If a folder holds one file with no siblings expected, it should not be a folder.
- If a folder mixes unrelated concerns, split it.

## Every top-level folder has a README

Each top-level directory contains a `README.md` that states:

1. **Purpose** — what belongs here in one sentence.
2. **Conventions** — any rules specific to this folder.
3. **Contents** — what the subfolders/files are, if not obvious.

## Depth

- Target **≤ 4 levels** deep from the repo root.
- A 5th level requires a one-line justification in the parent folder's README.
- Prefer flatter trees with good names over deep trees with vague ones.

## Grouping strategy

- **By domain/feature, not by type**, once the product grows. Co-locate the things a
  developer changes together (e.g. a feature's code, tests, and spec references) rather
  than scattering them across `controllers/`, `models/`, `views/`.
- **Tests mirror source.** `tests/` reflects the shape of `src/` one-to-one.
- **Generated content is isolated** in `artifacts/` and is never hand-edited.

## Special-purpose folders

| Folder | Rule |
|--------|------|
| `artifacts/` | Machine- or phase-generated only. Reproducible. Safe to delete and regenerate. |
| `config/` | Configuration only. No secrets committed. See [configuration-strategy.md](configuration-strategy.md). |
| `scripts/` | Executable tooling. Each script is documented and idempotent where possible. |
| `docs/decisions/` | Append-only. Records are never deleted, only superseded. |

## Empty-but-declared folders

Folders that the [repository structure](repository-structure.md) declares for future
rungs (e.g. `src/`, `tests/`) may be documented before they hold content. Keep them
described in the structure doc rather than committing empty placeholders.

## Naming

All folder names follow [naming-conventions.md](naming-conventions.md): `kebab-case`,
ASCII, no spaces, descriptive of purpose.
