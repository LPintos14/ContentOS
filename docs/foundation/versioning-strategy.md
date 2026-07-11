# Versioning Strategy

> Foundation #4. How we assign, increment, and reason about versions.

## Standard

We use [Semantic Versioning 2.0.0](https://semver.org): `MAJOR.MINOR.PATCH`.

| Increment | When | Example |
|-----------|------|---------|
| **MAJOR** | Backward-incompatible change | `1.4.2 → 2.0.0` |
| **MINOR** | Backward-compatible new capability | `1.4.2 → 1.5.0` |
| **PATCH** | Backward-compatible fix, no new capability | `1.4.2 → 1.4.3` |

Pre-release: `1.5.0-rc.1`, `2.0.0-beta.3`. Build metadata: `1.5.0+2026.07.11`.

## What is versioned

ContentOS has multiple independently versioned things. Each declares its version and
tracks it in its own `CHANGELOG.md` section.

| Artifact | Versioned as | Source of truth |
|----------|-------------|-----------------|
| The framework / product | SemVer git tags `vX.Y.Z` | Git tags + `CHANGELOG.md` |
| Each methodology phase | SemVer in its `phase.json` | The phase manifest |
| Each SPEC | Revision integer + status | The spec header |
| Decision records (ADR/CDR) | Immutable; superseded, not versioned | The decision log |
| Public APIs (once built) | API version in the path/header | The API contract |

## Conventional Commits drive versions

Commit types determine the next version automatically:

- `fix:` → PATCH
- `feat:` → MINOR
- `feat!:` / `fix!:` / `BREAKING CHANGE:` footer → MAJOR

This makes releases mechanical and auditable. See
[naming-conventions.md](naming-conventions.md#git) for the commit format.

## Compatibility promises

- Within a MAJOR line, no breaking changes to public contracts.
- Deprecations ship at least one MINOR before removal, announced in the `CHANGELOG.md`.
- MAJOR bumps ship with a migration note.

## The 0.x rule

Before `1.0.0`, the public contract is unstable: MINOR may break. Reaching `1.0.0` is a
[CDR](../decisions/cdr/) — a company commitment to stability, not just a technical event.
