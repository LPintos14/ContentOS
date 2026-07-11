# Knowledge System Design

> The deliverable of Phase 6. Design only. Copy to
> `artifacts/knowledge-system-design-<YYYY-MM-DD>.md`.

**Project:** `<name>`
**Designer:** Chief Software Architect (CTO)
**Date:** `<YYYY-MM-DD>`
**Base documents:** `<approved designs + the foundation documents absorbed by reference>`
**Status:** `Draft | Under Review | Approved`

---

## 1. Executive Summary

The knowledge system in one page: the tier model, what already existed vs. what this
design adds, and the learning loop that makes it a system rather than storage.

## 2. The Tier Model

The tiers, their mutability rules, and the trust/volume flow between them.

## 3. Knowledge Base (taxonomy)

| Knowledge type | Tier | Home | Owner | Lifecycle |
|----------------|------|------|-------|-----------|

Complete: every knowledge type the company produces appears exactly once.

## 4. Documentation

Integration of the docs-as-code foundation into the tiers; remaining gaps.

## 5. Memory

Working-memory assembly (engagement start) and write-back paths (engagement end);
the Curator's mediation rules.

## 6. Decision Records

Linkage discipline: decisions ↔ artifacts ↔ events; navigation paths.

## 7. Versioning

Per-tier versioning by reference to the strategy; supersession; "current of record"
mechanics.

## 8. Templates

The registry: template, owner, evolution path.

## 9. Prompt Library

Registry, classes, versioning, eval-gated change control, alteration rights.

## 10. Context Management

Assembly order, relevance rules, freshness verification, the hard budget, and what is
deliberately *not* loaded.

## 11. Long-term Memory

Retention per tier; distillation cadence; archived vs. kept-forever; compaction rules.

## 12. Search Strategy

Question-routing table; index-first navigation; fallbacks; declared triggers for
future search investments.

## 13. Learning Strategy

The closed loop with owners and cadences; how learnings feed standards, prompts,
briefs, and the autonomization trust gates.

## 14. Revisions and Consistency

Divergences from approved designs as named revisions (`REV-N`, continuing the numbering
of record); confirmation of consistency with the Worker Contract and the engine's event
model.

## 15. Open Questions

What this design could not settle, and which decision (ADR/CDR) or phase settles it.

---

### Sign-off
- **Designer:** Chief Software Architect (CTO) · `<date>`
- **Approved by:** `<stakeholder>` · `<date>`

> On approval, the taxonomy in §3 becomes the knowledge map of record, and the Curator's
> operating instructions derive from §§5–13 in the Implement rung.
