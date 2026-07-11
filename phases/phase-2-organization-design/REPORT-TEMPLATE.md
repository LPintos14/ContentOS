# Organization Design Document

> The deliverable of Phase 2. Design only — nothing implemented. Copy to
> `artifacts/organization-design-<YYYY-MM-DD>.md`.

**Project:** `<name>`
**Designer:** Chief Software Architect
**Date:** `<YYYY-MM-DD>`
**Inputs:** `<discovery report, architecture review, or stated assumptions>`
**Status:** `Draft | Under Review | Approved`

---

## 1. Executive Summary

The organization in one page: its shape, how many roles per layer, where humans sit,
where AI sits, and the one or two design choices that define it.

## 2. Assumptions

Where discovery has not answered a question the design depends on, the assumption is
stated here, numbered (`ASM-N`), with what would change if it proves false.

## 3. Organization Overview

The six layers and their roles at a glance, plus an organization diagram (text/Mermaid)
showing reporting and escalation lines.

| Layer | Roles | Human / AI / Hybrid |
|-------|-------|--------------------|

## 4. Role Specifications

Every role, grouped by layer, using exactly this shape:

### `<Role name>` `[Human | AI | Hybrid]` — `<layer>`
- **Mission:**
- **Responsibilities:**
- **Authority:**
- **Inputs:**
- **Outputs:**
- **KPIs:**
- **Communication:**
- **Decision rights:**
- **Escalation rules:**

## 5. Decision Rights Matrix

One row per decision type; exactly one owner per row.

| Decision type | Owner | Consulted | Informed |
|---------------|-------|-----------|----------|

## 6. Escalation Map

The escalation DAG: who escalates what to whom, and the triggers. Every path terminates
at a role with resolving authority.

## 7. Work Flow Trace

One representative piece of work traced end-to-end through the layers, proving every hop
lands on a defined role.

## 8. Autonomization Trajectory

Which roles are designed to shift Human → Hybrid → AI as the company climbs the ladder,
and what evidence/trust gates each shift.

## 9. Open Questions

What this design could not settle, and which phase or decision (ADR/CDR) must settle it.

---

### Sign-off
- **Designer:** Chief Software Architect · `<date>`
- **Approved by:** `<stakeholder>` · `<date>`

> Approval makes this the organization of record. Staffing, tooling, and automation in
> later phases implement *this* design — changes to it are new revisions, not silent drift.
