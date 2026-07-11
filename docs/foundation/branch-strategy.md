# Branch Strategy

> Foundation #17. How work flows through git branches.

## Model: Trunk-Based Development with short-lived branches

We optimize for a continuously releasable `main` and small, fast-merging changes over
long-lived divergent branches.

## Branches

| Branch | Role | Lifespan |
|--------|------|----------|
| `main` | The trunk. Always releasable. Protected. | Permanent |
| `feat/*`, `fix/*`, `docs/*`, `chore/*`, `refactor/*`, `spike/*` | One unit of work | Hours to a few days |
| `release/*` | Stabilize a release when needed (not required for every release) | Until released |
| `hotfix/*` | Urgent fix to a released version | Until merged & tagged |

Branch names follow [naming-conventions.md](naming-conventions.md#git):
`<type>/<ticket-or-slug>`.

## Rules

- **`main` is protected.** No direct pushes. All changes arrive via reviewed pull request.
- **Branch from `main`, merge to `main`.** Keep branches short-lived to avoid drift.
- **One concern per branch.** If you need "and" to describe it, split it.
- **Rebase or update before merge** so the branch reflects current `main`.
- **Delete the branch after merge.** Stale branches are removed.
- **Green before merge.** All required checks in [quality-standards.md](quality-standards.md)
  must pass.

## Merge method

- **Squash-merge** feature branches into `main`: one logical change = one commit, with a
  [Conventional Commit](naming-conventions.md#git) message. This keeps `main`'s history
  linear and readable.
- The squash message is what drives [versioning](versioning-strategy.md) and the
  [changelog](changelog-strategy.md).

## Hotfixes

1. Branch `hotfix/*` from the affected release tag.
2. Fix, review, and merge to `main`.
3. Tag a PATCH release and, if needed, back-port per the [release strategy](release-strategy.md).
