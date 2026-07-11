# Infrastructure Design

> The deliverable of Phase 7. Design only — nothing provisioned. Copy to
> `artifacts/infrastructure-design-<YYYY-MM-DD>.md`.

**Project:** `<name>`
**Designer:** Chief Software Architect (CTO)
**Date:** `<YYYY-MM-DD>`
**Base documents:** `<approved designs + foundation docs absorbed by reference>`
**Status:** `Draft | Under Review | Approved`

---

## 1. Executive Summary

The infrastructure in one page: the platform stance, what runs today vs. what is
deferred-with-trigger, and the RPO/RTO commitments.

## 2. Platform Stance

The provider consolidation position and its ADR path; what would justify an exception.

## 3–17. The 15 Components

One section per component, in this order: Repositories · Folder structure ·
Configuration · Secrets · Logging · Databases · Queues · Storage · CI/CD · Deployment ·
Monitoring · Testing · Backup · Disaster Recovery · Scalability strategy.

Each component section states:

- **Bucket:** designed-now | deferred-with-trigger.
- **Design** (if now): the concrete shape, integrated with the approved designs.
- **Trigger** (if deferred): metric, numeric threshold, decision vehicle (ADR).
- **Serves:** which approved workload(s) this component carries.

The **Scalability strategy** section consolidates every trigger in one table:

| Metric | Threshold | Activates | Vehicle |
|--------|-----------|-----------|---------|

## 18. Revisions and Consistency

Divergences from approved designs as named revisions (`REV-N`, continuing the numbering
of record); confirmation the design serves the event log, knowledge tiers, Worker
Contract, and CI-enforced gates.

## 19. Open Questions

What this design could not settle, and which decision (ADR/CDR) or phase settles it.

---

### Sign-off
- **Designer:** Chief Software Architect (CTO) · `<date>`
- **Approved by:** `<stakeholder>` · `<date>`

> On approval, the designed-now components become the Implement rung's first
> infrastructure SPECs (with ARF-02 as the leading ticket), and the trigger table becomes
> the standing growth plan.
