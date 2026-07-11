# Naming Conventions

> Foundation #3. How we name everything. Consistent names are a form of documentation.

## Golden rules

1. Names describe **intent**, not implementation.
2. Prefer clarity over brevity; never abbreviate unless the abbreviation is universal.
3. One concept, one name, everywhere. Never two names for the same thing.
4. English, always.

## Files and folders

| Kind | Convention | Example |
|------|-----------|---------|
| Folders | `kebab-case` | `phase-minus1-strategic-discovery/` |
| Markdown docs | `kebab-case.md` | `naming-conventions.md` |
| Templates | `<type>-template.md` | `adr-template.md` |
| Decision records | `<seq>-<slug>.md` | `0001-documentation-first-foundation.md` |
| Specs | `SPEC-<seq>-<slug>.md` | `SPEC-0007-billing-webhooks.md` |
| Scripts | `kebab-case` + extension | `sync-artifacts.py` |

## Decision & spec identifiers

- **ADR:** `ADR-NNNN` — zero-padded, 4 digits, sequential, never reused.
- **CDR:** `CDR-NNNN` — same scheme, independent sequence.
- **SPEC:** `SPEC-NNNN` — same scheme, independent sequence.
- Identifiers are permanent. A superseded record keeps its number forever.

## Code (applies once the Implement rung begins)

| Element | Convention | Notes |
|---------|-----------|-------|
| Packages / modules | `lower_snake` or `kebab-case` per language norm | Follow the ecosystem |
| Types / classes | `PascalCase` | |
| Functions / methods | `camelCase` or `snake_case` per language norm | Consistent within a language |
| Constants | `UPPER_SNAKE_CASE` | |
| Booleans | `is`/`has`/`can`/`should` prefix | `isReady`, `hasAccess` |
| Env vars | `UPPER_SNAKE_CASE`, namespaced | `CONTENTOS_DB_URL` |

## Git

- **Branches:** `<type>/<ticket-or-slug>` — `feat/billing-webhooks`, `fix/1234-null-user`.
  Types: `feat`, `fix`, `docs`, `chore`, `refactor`, `spike`, `release`.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org) —
  `type(scope): summary`. See [versioning-strategy.md](versioning-strategy.md).
- **Tags:** `v<MAJOR>.<MINOR>.<PATCH>` — `v1.4.0`.

## Forbidden

- Spaces in file or folder names.
- Non-ASCII in identifiers, paths, or branch names.
- `misc`, `temp`, `stuff`, `new`, `final`, `v2` as names — they describe nothing.
- Personal names in shared code or folders.
