# Release Strategy

> Foundation #18. How a change becomes a released version.

## Principles

- `main` is **always releasable**. Releasing is a routine, low-drama event.
- Releases are **cut from `main`** at a chosen commit and identified by a git tag.
- Every release is **traceable**: tag → changelog entry → merged PRs → SPECs/ADRs/CDRs.

## Cadence

- **Continuous / on-demand** for PATCH and MINOR: release when valuable work is ready.
- **Deliberate** for MAJOR: a MAJOR release is a [CDR](../decisions/cdr/) because it
  changes a public promise.

## The release checklist

1. Confirm `main` is green against all [quality standards](quality-standards.md).
2. Determine the next version from the merged Conventional Commits
   ([versioning-strategy.md](versioning-strategy.md)).
3. Freeze `[Unreleased]` in [`CHANGELOG.md`](../../CHANGELOG.md) into the new version + date.
4. Tag `vX.Y.Z` on the release commit.
5. Publish the build/artifacts (once the product has them).
6. Open a fresh `[Unreleased]` section.

## Environments (once the product runs)

```
main ──▶ staging (auto)  ──▶ production (promoted)
```

- Merges to `main` deploy to **staging** automatically.
- **Production** is a promotion of a specific tag, gated by the
  [review process](review-process.md) sign-off.
- Promotions are versioned and reversible.

## Rollback

- Every release is reversible: redeploy the previous tag.
- A rollback is recorded in the `CHANGELOG.md` and, if it reveals a process gap, in an ADR.

## Pre-releases

Use `-rc.N` / `-beta.N` tags to validate a candidate before the final version. Pre-release
tags never deploy to production.
