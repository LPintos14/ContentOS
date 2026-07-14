# ADR-0011: Learnings register — one file per entry

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-14 |
| **Deciders** | CTO; Stakeholder (via approved roadmap M6) |
| **Owner** | Knowledge Curator (operation); CTO (format) |
| **Supersedes** | — |
| **Related** | [SPEC-0006](../../../specs/SPEC-0006-knowledge-v1.md), REV-9, OQ-14, [Knowledge System Design](../../../artifacts/knowledge-system-design-2026-07-11.md) §§3, 11, 13 |

## Context

REV-9 created the Distilled tier's home; OQ-14 left its format open: one file per
learning vs. one indexed register file. The format determines merge behavior (multiple
writers proposing learnings), searchability, and supersession mechanics.

## Decision

**One markdown file per entry** (`artifacts/learnings/LRN-NNNN-<slug>.md`) **plus a
curated index README**. Each entry carries: ID, Type (`learning | post-mortem |
pattern`), Date, Status (`Active | Superseded | Pruned`), **Sources (≥ 1 citation —
an event, PR, commit, or artifact; uncited learnings are rejected by CI)**, Tags, and a
body in Learning / Why / How-to-apply form. Supersession and pruning happen by status
change + index update — the file remains (even forgetting is on the record, per the
knowledge design §11).

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **A. One file per entry + index (chosen)** | Merge-friendly (no single-file contention — the Curator mediates placement, not line conflicts); typed IDs make grep precise; same pattern as ADRs/artifacts | Index must stay fresh — solved mechanically (`check_index` in CI) |
| B. One register file | Single place to read | Every concurrent proposal collides in one file; supersession edits history in place |
| C. JSONL (like events) | Machine-friendly | Learnings are prose for humans and agents to *read*; the episodic tier already has JSONL — wrong tier, wrong mutability |

## Consequences

- **Positive:** the register scales by addition; CI enforces citation discipline
  (distillation cites its sources — knowledge design's audit rule) and index freshness;
  the semantic-search trigger (> 200 entries) counts files trivially.
- **Trade-offs:** two-step writes (file + index row) — accepted; the check makes
  forgetting impossible rather than relying on memory.
- **Follow-ups:** M7's digest reports register activity (the write-only-noise
  detector); the Quality Manager's audit of the Curator (OQ-16) lands in M8.

## Compliance

`check_index` validates schema + index membership in CI; `audit_links` verifies source
citations resolve; OQ-14 is closed.
