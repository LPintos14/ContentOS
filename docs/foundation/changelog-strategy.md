# Changelog Strategy

> Foundation #12. How we record what changed, for humans. See the living file:
> [`CHANGELOG.md`](../../CHANGELOG.md).

## Standard

We follow [Keep a Changelog](https://keepachangelog.com). The changelog is **for humans**,
not a `git log` dump. It answers: *"What changed that I, a user of this, should know?"*

## Structure

- One `CHANGELOG.md` at the repository root.
- Newest version first.
- An `[Unreleased]` section at the top collects changes as they merge.
- On release, `[Unreleased]` is renamed to the new version with a date, and a fresh
  `[Unreleased]` is opened.

## Categories

Each version groups entries under these headings (omit empty ones):

- **Added** — new capabilities.
- **Changed** — changes to existing behavior.
- **Deprecated** — soon-to-be-removed capabilities.
- **Removed** — capabilities removed this release.
- **Fixed** — bug fixes.
- **Security** — vulnerabilities addressed.

## Rules

- Every user-facing change updates `[Unreleased]` **in the same pull request**. A PR that
  changes behavior without a changelog entry fails [review](review-process.md).
- Write entries from the reader's perspective, imperative mood: *"Add phase gating to the
  orchestrator,"* not *"added gating."*
- Link each entry to its SPEC, ADR/CDR, or PR where useful.
- Internal-only changes (refactors, tests, docs tooling) may be omitted or grouped tersely.
- Versions and dates here match the git tags from [versioning-strategy.md](versioning-strategy.md).

## Relationship to commits and releases

Conventional Commits feed the changelog; a human curates it for clarity. The
[release process](release-strategy.md) freezes `[Unreleased]` into the released version.
