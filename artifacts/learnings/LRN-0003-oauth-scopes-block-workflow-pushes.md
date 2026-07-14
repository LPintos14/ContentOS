# LRN-0003: OAuth scopes block workflow pushes

| Field | Value |
|-------|-------|
| **Type** | learning |
| **Date** | 2026-07-11 |
| **Status** | Active |
| **Sources** | M1 session: push of .github/workflows/ci.yml rejected ("refusing to allow an OAuth App to create or update workflow ... without workflow scope"); resolved via gh auth refresh -s workflow |
| **Tags** | platform, ci, github, credentials |

**Learning:** GitHub's default `gh` OAuth token cannot push workflow files; the first CI
workflow push fails with a scope error and requires an interactive
`gh auth refresh -h github.com -s workflow` (browser device-code flow).

**Why:** The failure arrives at the worst moment (first CI setup) and its fix needs the
human's browser — an unplanned human intervention point mid-milestone.

**How to apply:** When platform work will touch `.github/workflows/`, verify token
scopes *before* starting (`gh auth status`), and schedule the scope refresh with the
stakeholder as an explicit step. Applies to any instance repo gaining CI.
