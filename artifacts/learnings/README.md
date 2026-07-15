# Learnings Register

**Purpose:** the Distilled tier's home (REV-9, [ADR-0011](../../docs/decisions/adr/0011-learnings-one-file-per-entry.md)) —
what the company has learned, cited to its sources, feeding better briefs, standards,
and prompts. Curated by the **Knowledge Curator** role; entries are proposed by anyone,
placed by the Curator.

## Answering "has X been tried?"

This register is the routed destination for that question (knowledge design §12):
scan the index below by tag/title; every entry cites the episodes that produced it, so
the answer comes with its evidence. Second stop: the event log via `task list` history.

## Index

| ID | Title | Type | Tags | Status |
|----|-------|------|------|--------|
| [LRN-0001](LRN-0001-fixture-manifests-must-be-distinct.md) | Fixture manifests must be distinct per phase | learning | testing, fixtures | Active |
| [LRN-0002](LRN-0002-legacy-fallbacks-must-be-instance-scoped.md) | Legacy fallbacks must be instance-scoped | learning | isolation, migration | Active |
| [LRN-0003](LRN-0003-oauth-scopes-block-workflow-pushes.md) | OAuth scopes block workflow pushes | learning | platform, ci | Active |
| [LRN-0004](LRN-0004-ci-detached-head-breaks-git-pull.md) | CI detached HEAD breaks git-pull upgrade paths | learning | ci, git, installer | Active |

## Writing an entry

1. Copy the shape of any entry: header table (ID, Type, Date, Status, **Sources ≥ 1**,
   Tags) + **Learning / Why / How to apply** body.
2. Name it `LRN-NNNN-<slug>.md` (next free number; never reused).
3. Add the index row **in the same change** — CI (`check_index`) rejects unindexed or
   unsourced entries.
4. Supersede/prune by flipping Status and updating the index; files are never deleted
   (even forgetting is on the record).
