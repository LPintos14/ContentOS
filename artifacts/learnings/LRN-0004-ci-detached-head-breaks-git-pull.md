# LRN-0004: CI detached HEAD breaks git-pull upgrade paths

| Field | Value |
|-------|-------|
| **Type** | learning |
| **Date** | 2026-07-14 |
| **Status** | Active |
| **Sources** | PR #9 CI failure (run 29370273887): install.sh re-run test; fix in install.sh (symbolic-ref guard) |
| **Tags** | ci, git, installer, platform |

**Learning:** `actions/checkout` leaves the repository at a detached HEAD; anything
cloned *from* that checkout has no tracking branch, so `git pull --ff-only` upgrade
paths fail in CI while passing locally (where a branch is always checked out).

**Why:** The installer's upgrade path looked correct in every local run; only CI's
different git topology exposed it. Environment-shape differences between local and CI
are a distinct defect class from logic bugs.

**How to apply:** Any script that pulls/upgrades a git checkout must first check
`git symbolic-ref -q HEAD` and degrade gracefully (fetch-only) when detached. When a
CI failure contradicts a green local run, diff the *environment shape* (HEAD state,
paths, permissions) before diffing the code.
