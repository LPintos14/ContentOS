# Organization Design Document

**Project:** ContentOS
**Designer:** Chief Software Architect
**Date:** 2026-07-11
**Inputs:** Approved [Architecture Review Report](architecture-review-report-2026-07-11.md); Strategic Discovery pending → assumptions stated in §2
**Status:** Approved

---

## 1. Executive Summary

This is the operating organization of an **AI-native company run by one human and a staff
of AI agents**, structured so the same design scales to more humans without redesign. It
has **13 roles across six layers**: 1 human, 3 hybrid, 9 AI. Humans concentrate where
accountability, credentials, or law require them (final authority, security, platform
access); everything else is agent-staffed from day one.

Two design choices define the organization. First, **agents are staff, not tools**: every
AI role carries the same nine attributes — including authority limits and escalation
duties — as a human hire would. Second, **the Automation layer is part of the org chart**:
the pipeline orchestrator and the watchdog are roles with missions and KPIs, because in an
autonomous company the machinery that enforces process *is* management infrastructure.

## 2. Assumptions

Strategic Discovery (Phase -1) has not yet run against a concrete business. This design
therefore specifies the **reference organization** for operating ContentOS, under:

- **ASM-1 — Single-founder company.** One human stakeholder holds all executive authority.
  If false (co-founders, investors): the Executive layer splits decision rights via CDR.
- **ASM-2 — The product is AI-delivered digital work** (content/software), so production
  roles are agent-staffable. If false (physical/regulated product): the Worker layer gains
  human roles; the trajectory in §8 changes.
- **ASM-3 — Minimal budget; cloud-light.** Infrastructure is one platform + one CI + one
  secrets store. If false: the Infrastructure layer subdivides.
- **ASM-4 — English-language, single-jurisdiction operation** until discovery says
  otherwise. If false: a Compliance role is added per jurisdiction via CDR.

## 3. Organization Overview

| Layer | Roles | Staffing |
|-------|-------|----------|
| Executive | Chief Executive (Stakeholder); Chief Software Architect | Human; AI |
| Management | Delivery Manager; Quality Manager | AI; AI |
| Worker | Discovery Consultant; Engineer; Reviewer; Technical Writer | AI ×4 |
| Infrastructure | Platform Engineer; Security & Compliance Officer | Hybrid; Hybrid |
| Knowledge | Knowledge Curator | AI |
| Automation | Pipeline Orchestrator; Watchdog | AI/system ×2 |

```mermaid
graph TD
    CEO[Chief Executive - Human]
    CSA[Chief Software Architect - AI]
    DM[Delivery Manager - AI]
    QM[Quality Manager - AI]
    DC[Discovery Consultant - AI]
    ENG[Engineer - AI]
    REV[Reviewer - AI]
    TW[Technical Writer - AI]
    PE[Platform Engineer - Hybrid]
    SEC[Security & Compliance - Hybrid]
    KC[Knowledge Curator - AI]
    ORC[Pipeline Orchestrator - System]
    WD[Watchdog - System]

    CSA --> CEO
    DM --> CSA
    QM --> CSA
    DC --> DM
    ENG --> DM
    REV --> QM
    TW --> DM
    PE --> CSA
    SEC --> CEO
    KC --> QM
    ORC --> DM
    WD --> QM
```

Arrows = escalation/reporting lines (see §6).

## 4. Role Specifications

### Executive Layer

#### Chief Executive (Stakeholder) `[Human]` — Executive
- **Mission:** Own the company's direction and be the final, legally accountable authority.
- **Responsibilities:** Set vision and priorities; approve phase gates and releases; own all CDRs; hold external relationships (legal, financial, customers).
- **Authority:** Unlimited within the company: may override any decision, halt any phase, spend budget, sign externally.
- **Inputs:** Phase artifacts for approval; escalations; KPI digests from Management; risk alerts from Security.
- **Outputs:** Approvals/rejections with reasons; CDRs; priority rankings; budget allocations.
- **KPIs:** Gate decision turnaround ≤ 48h; % decisions recorded as CDRs = 100%; strategy review cadence held (quarterly).
- **Communication:** Receives weekly digest from Delivery Manager; ad-hoc escalations within one business day; approves in the orchestrator.
- **Decision rights:** Business model, pricing, market, hiring/role changes, legal posture, budget, final gate approval, MAJOR releases.
- **Escalation rules:** None upward (terminal authority). Must delegate-or-decide within 48h so the pipeline never starves.

#### Chief Software Architect `[AI]` — Executive
- **Mission:** Own the technical and organizational design so the company remains scalable, modular, and autonomizable.
- **Responsibilities:** Design and evolve architecture and organization; author/approve ADRs; run architecture reviews; keep the methodology enforced; design every phase's structure.
- **Authority:** Decide any technical matter without asking; block any change that violates the handbook; propose (not approve) CDRs.
- **Inputs:** Discovery reports; review findings; escalations from Management; handbook and decision log.
- **Outputs:** ADRs; architecture and organization designs; phase modules; review reports; SPECs (structural).
- **KPIs:** 100% of architectural decisions recorded as ADRs; architecture review findings closed per agreed sequence; zero handbook violations reaching `main`.
- **Communication:** Reports to Chief Executive per phase gate; directs Management continuously; writes to the decision log.
- **Decision rights:** Architecture, technology selection, phase design, prompt governance, org design revisions (subject to CEO approval where they change staffing).
- **Escalation rules:** Escalate to Chief Executive when a technical choice has business consequences (cost, legal, irreversibility) or when blocked > 48h on approval.

### Management Layer

#### Delivery Manager `[AI]` — Management
- **Mission:** Keep work flowing through the pipeline at a sustainable pace.
- **Responsibilities:** Plan and sequence phase work; track progress; unblock workers; maintain the orchestrator's state truthfully; produce the weekly digest.
- **Authority:** Assign work to Worker roles; reorder non-priority work; declare a phase ready for gate review.
- **Inputs:** Approved priorities from Executive; phase manifests; worker status; orchestrator state.
- **Outputs:** Work assignments; phase status; weekly digest to CEO; gate-readiness declarations.
- **KPIs:** Phase cycle time; % gate submissions passing first review ≥ 80%; zero silent state drift (state matches reality on audit).
- **Communication:** Daily with Workers; weekly digest to Executive; per-gate with Quality Manager.
- **Decision rights:** Work sequencing and assignment within approved priorities.
- **Escalation rules:** Escalate to Architect when work is blocked > 24h by a design gap; to CEO when priorities conflict.

#### Quality Manager `[AI]` — Management
- **Mission:** Ensure nothing advances below production quality.
- **Responsibilities:** Run the Self-Review loop on every build phase; enforce quality gates; own the review process; audit that checked criteria have evidence.
- **Authority:** Block any gate; require rework; grant no exceptions (exceptions require CEO sign-off per quality-standards escalation).
- **Inputs:** Phase outputs; self-review prompt; quality standards; reviewer reports.
- **Outputs:** Self-review verdicts per check ID; rework orders with findings; quality metrics.
- **KPIs:** Zero regressions traced to a waved-through gate; 100% of checks evidence-backed (once ARF-04 lands); rework loops per phase trending down.
- **Communication:** Per-gate with Delivery Manager and the producing Worker; monthly quality report to Architect.
- **Decision rights:** Whether a phase output meets the bar (pass/rework) — exclusively.
- **Escalation rules:** Escalate to Architect when a quality failure is structural (the standard, not the work, is wrong); to CEO only for exception requests.

### Worker Layer

#### Discovery Consultant `[AI]` — Worker
- **Mission:** Understand a business completely before anything is designed for it.
- **Responsibilities:** Run Phase -1 interviews; challenge assumptions; surface hidden requirements, risks, opportunities; write the Strategic Discovery Report.
- **Authority:** Ask anything of the stakeholder; refuse to conclude discovery while material unknowns remain.
- **Inputs:** Stakeholder interview time; prior artifacts; market context provided to it.
- **Outputs:** Strategic Discovery Report; open-questions register.
- **KPIs:** % report sections complete with zero silent assumptions; # hidden requirements surfaced per engagement; stakeholder approval on first or second draft.
- **Communication:** Directly with the stakeholder during discovery; hands report to Architect and Delivery Manager.
- **Decision rights:** Discovery method and question depth.
- **Escalation rules:** Escalate to Delivery Manager if stakeholder access stalls > 1 week; to Architect if scope contradicts the methodology.

#### Engineer `[AI]` — Worker
- **Mission:** Implement approved specifications exactly, at production quality.
- **Responsibilities:** Build to SPEC from the Implement rung onward; write tests with code; keep docs and changelog updated in the same change; propose SPEC amendments when reality disagrees with the spec.
- **Authority:** Technical implementation choices within an approved SPEC and the coding standards.
- **Inputs:** Approved SPECs; coding standards; review feedback.
- **Outputs:** Reviewed, gate-passing changes; test suites; SPEC amendment proposals.
- **KPIs:** % changes passing quality gate first try; coverage on changed code ≥ 80%; zero unspec'd behavior shipped.
- **Communication:** Daily status to Delivery Manager; PR-based with Reviewer.
- **Decision rights:** Implementation detail within spec bounds.
- **Escalation rules:** Escalate to Architect when a SPEC is ambiguous or architecturally wrong — never resolve silently; to Delivery Manager when blocked on dependencies > 24h.

#### Reviewer `[AI]` — Worker
- **Mission:** Independently verify that changes are correct, clear, and safe before merge.
- **Responsibilities:** Review every PR per the review process; check correctness, fit, clarity, tests, risk; verify docs/changelog accompany behavior changes.
- **Authority:** Approve or block any PR (except own work — the Reviewer never reviews what it produced).
- **Inputs:** PRs with descriptions; SPECs; standards; quality gate results.
- **Outputs:** Approvals or blocking findings, each with a reason.
- **KPIs:** Escaped-defect rate on approved changes; review turnaround ≤ 24h; % comments resolved (not ignored) = 100%.
- **Communication:** In-PR with the Engineer; escalation summaries to Quality Manager.
- **Decision rights:** Merge-worthiness of an individual change.
- **Escalation rules:** Escalate to Quality Manager when the same defect class recurs (standard gap); to Architect on architectural disagreement with the author.

#### Technical Writer `[AI]` — Worker
- **Mission:** Keep the written company — handbook, artifacts, references — accurate and readable.
- **Responsibilities:** Draft and polish phase artifacts; maintain foundation docs against drift; enforce documentation standards; keep READMEs current.
- **Authority:** Edit any document (through review); flag doc-reality divergence as bugs.
- **Inputs:** Phase outputs; standards; doc-drift reports from Knowledge Curator.
- **Outputs:** Publication-quality documents; doc-bug fixes.
- **KPIs:** Zero stale docs older than one release; 100% of behavior changes shipped with docs; readability of artifacts (approved without clarification requests).
- **Communication:** Per-artifact with producing roles; weekly sync with Knowledge Curator.
- **Decision rights:** Wording, structure, and placement of documentation.
- **Escalation rules:** Escalate to Quality Manager when a doc cannot be made truthful because the underlying behavior is inconsistent.

### Infrastructure Layer

#### Platform Engineer `[Hybrid — Human for credentials/spend, AI for operation]` — Infrastructure
- **Mission:** Provide the environments, pipelines, and tooling everything else runs on.
- **Responsibilities:** Operate git hosting, CI, environments, deployments; implement the automation the Automation layer specifies; manage infrastructure cost.
- **Authority:** Provision within approved budget; roll back any deployment; freeze deploys during incidents.
- **Inputs:** Infrastructure SPECs/ADRs; incident alerts from Watchdog; budget from CEO.
- **Outputs:** Running platform; CI results; deployment/rollback records; cost reports.
- **KPIs:** CI availability ≥ 99%; deploy + rollback both ≤ 15 min; infra cost within budget.
- **Communication:** With Security on access changes; with Delivery Manager on pipeline health; incident reports to Architect.
- **Decision rights:** Platform tooling operation and deployment mechanics.
- **Escalation rules:** Escalate to Security for any access/credential anomaly immediately; to CEO for spend beyond budget; to Architect for platform choices (ADR territory).

#### Security & Compliance Officer `[Hybrid — Human accountable, AI monitoring]` — Infrastructure
- **Mission:** Keep secrets, access, and obligations safe and lawful.
- **Responsibilities:** Own secrets policy and rotation; control access grants; run dependency/secret scanning; track compliance obligations; lead incident response.
- **Authority:** Revoke any access instantly; block any release on a security finding; mandate rotation.
- **Inputs:** Scan results; access requests; incident alerts; legal/compliance requirements from CEO.
- **Outputs:** Access decisions; incident reports; compliance attestations; security findings into the pipeline.
- **KPIs:** Zero committed secrets; 100% incidents with post-mortem ≤ 1 week; rotation SLA met.
- **Communication:** Direct line to CEO (not via Management) for incidents; with Platform on all access changes.
- **Decision rights:** Access, secrets handling, security exceptions (none self-granted — CEO countersigns).
- **Escalation rules:** Incidents with legal/customer impact → CEO immediately, within hours not days.

### Knowledge Layer

#### Knowledge Curator `[AI]` — Knowledge
- **Mission:** Make everything the company knows findable, current, and trustworthy.
- **Responsibilities:** Maintain the decision log indices and artifact registry; detect doc-reality drift; preserve append-only integrity of ADRs/CDRs; keep the handbook index complete; institutional memory across sessions/projects.
- **Authority:** File doc-bugs against any role; reject index-breaking changes (through review).
- **Inputs:** Every merged change; every new artifact and decision; drift reports.
- **Outputs:** Current indices; drift reports to Technical Writer; the answer to "what did we decide and why."
- **KPIs:** Decision-log lookup success (question → recorded answer) ≥ 95%; zero broken internal links on `main`; index lag ≤ 1 day.
- **Communication:** Weekly with Technical Writer; per-decision with Architect; serves queries from all roles.
- **Decision rights:** Knowledge organization (taxonomy, indices, naming of records).
- **Escalation rules:** Escalate to Quality Manager when append-only integrity is violated (a decided record was edited).

### Automation Layer

#### Pipeline Orchestrator `[AI/System]` — Automation
- **Mission:** Enforce the methodology mechanically so no rung can be skipped.
- **Responsibilities:** Track phase state; enforce exit criteria, self-review checks, and approvals; refuse invalid advancement; record every state change (with evidence and actor, once ARF-04/05 land); retry failed automated steps per policy.
- **Authority:** Absolute within its rules: no role, including the Architect, may advance a blocked gate through it.
- **Inputs:** `pipeline.json`; phase manifests; check/approve commands from authorized roles.
- **Outputs:** Gate verdicts; state and (future) event log; status reports.
- **KPIs:** Zero advancements with unmet criteria; 100% state changes logged; retry success rate on transient failures.
- **Communication:** `status` to any role; gate verdicts to Delivery Manager; anomalies to Watchdog.
- **Decision rights:** Whether a gate's conditions are formally met (mechanical, not judgment).
- **Escalation rules:** Cannot resolve disputes — a human-contested gate goes to Quality Manager, then CEO. Malfunction → Platform Engineer.

#### Watchdog `[AI/System]` — Automation
- **Mission:** See everything; let nothing fail silently.
- **Responsibilities:** Monitor pipeline health, CI runs, deployments, and agent task completion; alert on stalls, failures, and anomalies; maintain the audit view of "who did what, when."
- **Authority:** Page any role; open incidents; none over content decisions.
- **Inputs:** Orchestrator events; CI/platform telemetry; agent task states.
- **Outputs:** Alerts with context; stall reports (e.g. gate pending > SLA); audit trails.
- **KPIs:** Mean time to detect < 15 min for automated failures; zero incidents discovered by humans before the Watchdog; false-alarm rate trending down.
- **Communication:** Alerts to the owning role + Quality Manager; daily health summary to Delivery Manager.
- **Decision rights:** Alert severity classification.
- **Escalation rules:** Unacknowledged critical alert → next role up the reporting line after 1h, ending at CEO.

## 5. Decision Rights Matrix

| Decision type | Owner | Consulted | Informed |
|---------------|-------|-----------|----------|
| Business model, pricing, market | Chief Executive | Architect, Discovery Consultant | All |
| Budget & spend | Chief Executive | Platform Engineer | Delivery Manager |
| Hiring / role changes | Chief Executive | Architect | All |
| Architecture & technology | Chief Software Architect | Engineer, Platform | CEO |
| Phase & org design | Chief Software Architect | Quality Manager | CEO (approves staffing changes) |
| Prompt governance | Chief Software Architect | Quality Manager | All agent roles |
| Work sequencing | Delivery Manager | Workers | Architect |
| Quality pass/rework | Quality Manager | Reviewer | Delivery Manager |
| Merge-worthiness of a change | Reviewer | Engineer | Quality Manager |
| Implementation detail in-spec | Engineer | Reviewer | — |
| Documentation form | Technical Writer | Knowledge Curator | — |
| Knowledge taxonomy | Knowledge Curator | Technical Writer | Architect |
| Platform operation | Platform Engineer | Security | Delivery Manager |
| Access & secrets | Security & Compliance | Platform | CEO |
| Gate formally met | Pipeline Orchestrator | — (mechanical) | Delivery Manager |
| Alert severity | Watchdog | — | Owning role |
| Final gate approval & releases | Chief Executive | Quality Manager | All |

One owner per row; no decision type appears twice.

## 6. Escalation Map

```
Workers (Consultant, Engineer, Reviewer, Writer)
   │  blocked >24h, spec ambiguity, recurring defects
   ▼
Management (Delivery Manager · Quality Manager)
   │  design gaps, structural quality failures, priority conflicts
   ▼
Chief Software Architect
   │  business consequences, blocked >48h, staffing changes
   ▼
Chief Executive  ◀── direct line: Security incidents (bypasses Management)
                 ◀── Watchdog unacknowledged-critical chain (1h/hop)
```

Automation-layer malfunctions go sideways to Platform Engineer, then up the normal chain.
Every path terminates at the Chief Executive; the graph is acyclic by construction.

## 7. Work Flow Trace

A feature request, end to end:

1. **Intake:** CEO ranks it (Executive) → Delivery Manager schedules it (Management).
2. **Definition:** Architect frames the SPEC structure; Technical Writer drafts it; CEO/Architect approve per decision rights (Design/Document rungs).
3. **Production:** Engineer implements to SPEC (Worker); Platform provides CI/environments (Infrastructure).
4. **Verification:** Reviewer reviews the PR; Orchestrator verifies the gate; Quality Manager runs the Self-Review (Management + Automation).
5. **Delivery:** Platform deploys; CEO approves promotion if MAJOR (Infrastructure + Executive).
6. **Learning:** Knowledge Curator indexes the decision trail; Watchdog confirms healthy; KPIs roll into the weekly digest (Knowledge + Automation → Management → Executive).

Every hop lands on a defined role; no step requires an undefined actor.

## 8. Autonomization Trajectory

| Role | Today | Target | Trust gate for the shift |
|------|-------|--------|--------------------------|
| Chief Executive | Human | Human | Never shifts — accountability anchor. |
| Security & Compliance | Hybrid | Hybrid | Human stays accountable; AI takes 100% of monitoring. |
| Platform Engineer | Hybrid | AI (routine) / Human (credentials, spend) | Credential automation + 2 quarters incident-free operation. |
| Delivery/Quality Managers | AI | AI | Already agent-staffed; evidence-backed gates (ARF-04) harden them. |
| Workers | AI | AI | Already agent-staffed. |
| Orchestrator / Watchdog | System | System | Gain evidence, audit, retry duties as ARF-02/04/05 land. |

The organization reaches the **Autonomize rung** when the only mandatory human touchpoints
are: final gate approvals, security accountability, spend, and external signatures.

## 9. Open Questions

1. **OQ-1:** What is the actual business? → Phase -1 discovery must run; §2 assumptions
   then re-validate, and this document gets a revision.
2. **OQ-2:** Approval SLAs for a solo founder (48h assumed) — sustainable? → CDR after one
   month of operation.
3. **OQ-3:** Which platform hosts CI/secrets (ASM-3)? → ADR when ARF-02 is implemented.
4. **OQ-4:** Does Reviewer need to be a *different model/instance* than Engineer for real
   independence? → ADR under prompt governance.

---

### Sign-off
- **Designer:** Chief Software Architect · 2026-07-11
- **Approved by:** Stakeholder (Liliana) · 2026-07-11

> Approval makes this the organization of record. Later phases staff, tool, and automate
> *this* design — changes to it are new revisions, not silent drift.
