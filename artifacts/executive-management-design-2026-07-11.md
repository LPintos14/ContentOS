# Executive & Management Design

**Project:** ContentOS
**Designer:** Chief Software Architect
**Date:** 2026-07-11
**Base document:** [Organization Design](organization-design-2026-07-11.md) (Approved 2026-07-11)
**Status:** Approved

---

## 1. Executive Summary

The executive team is five roles: **CEO `[Human]`, CTO `[AI]`, COO `[AI]`, CMO `[AI]`,
CFO `[Hybrid]`**. The founder remains the only human with final authority; the four other
seats are agent-staffed executives she reviews by outcomes, not steps.

This design is the first formal revision of the approved organization: the Executive
layer grows from 2 to 5 roles (REV-1), the Chief Software Architect role is absorbed into
the CTO seat (REV-2), every Phase 2 role is re-parented under exactly one executive
(REV-3), and budget ownership moves from "CEO owns all spend" to "each executive owns a
category, CEO approves totals" (REV-4). Security & Compliance deliberately stays **outside**
the C-suite departments, reporting straight to the CEO, to preserve its independence.

In a solo-founder company these seats are not headcount — they are **delegation
boundaries**: each is the named owner the founder hands a domain to as trust accrues,
which is exactly the autonomization trajectory the base design commits to.

## 2. Revisions to the Base Organization

### REV-1 — Executive layer expands from 2 to 5 roles
- **Changes:** Adds COO, CMO, CFO seats alongside CEO and the technology seat.
- **Why:** Operations, market, and money need named owners before the company scales;
  leaving them implicitly with the CEO recreates the approval bottleneck (base OQ-2).
- **Touches:** Base §3 (overview), §4 Executive layer.

### REV-2 — Chief Software Architect is absorbed into the CTO seat
- **Changes:** The CTO holds the master-prompt identity (architecture, ADRs, phase design)
  plus executive duties (technology strategy, department ownership).
- **Why:** Same accountability, executive-grade wrapper; avoids two overlapping
  technology authorities.
- **Touches:** Base §4 (Chief Software Architect spec — superseded by §3 CTO below);
  decision-matrix rows naming "Chief Software Architect" now read "CTO".

### REV-3 — All roles re-parented under the C-suite
- **Changes:** Department map in §4; Management/Worker/Infrastructure/Knowledge/Automation
  roles each report into exactly one executive. Security & Compliance reports to the CEO
  directly (not a C-suite department).
- **Why:** No orphan roles; escalation gains one executive hop but stays acyclic.
- **Touches:** Base §3 diagram, §6 escalation map.

### REV-4 — Budget ownership decentralizes
- **Changes:** "Budget & spend" splits: category ownership per executive (§7), CFO
  prepares and monitors the whole, CEO approves totals and any out-of-envelope spend.
- **Why:** "CEO owns all spend" does not survive delegation; unowned budget lines get
  spent by nobody and audited by nobody.
- **Touches:** Base §5 rows "Budget & spend"; CEO spec (Authority).

### REV-5 — Weekly digest re-routes through the COO
- **Changes:** The Delivery Manager's weekly digest goes to the COO, who curates the
  company-wide digest to the CEO.
- **Why:** The CEO reviews one integrated picture, not N department feeds.
- **Touches:** Base §4 Delivery Manager (Communication), CEO (Inputs).

## 3. Executive Specifications

### CEO `[Human]`
- **Mission:** Own the company's direction, capital, and external face; be the final and legally accountable authority.
- **Responsibilities:** Set vision, strategy, and priorities; approve budgets, gates, and MAJOR releases; own all CDRs; hold every external relationship (legal, banking, customers, partners); staff and re-staff the executive seats.
- **Decision authority:** Unlimited internally; may override any executive with a recorded reason (an override without a record is itself a governance failure).
- **KPIs:** Gate/approval turnaround ≤ 48h; 100% strategic decisions recorded as CDRs; runway visibility ≥ 6 months at all times; quarterly strategy review held.
- **Communication model:** Receives the COO's weekly integrated digest and the CFO's monthly financial pack; ad-hoc direct lines from Security (incidents) and any executive (escalations); communicates decisions through the orchestrator and CDRs.
- **Department ownership:** The four executives; Security & Compliance (direct staff function).
- **Budget ownership:** Approves total budget and every out-of-envelope request; owns the contingency reserve.
- **Escalation model:** Terminal — nothing escalates past the CEO. Must decide-or-delegate within 48h so the pipeline never starves.
- **Expected deliverables:** Approved budget (quarterly); CDRs (per decision); priority ranking (monthly); gate approvals (per phase).
- **Failure handling:** Detected by breached turnaround SLAs, runway surprises, or reversed strategic bets. Response: self-imposed mitigation only — advisory review cadence, decision post-mortems, and (per base OQ-2) a CDR after one month evaluating whether approval SLAs are sustainable. Honest limit: a solo founder cannot be replaced by this document.
- **Success criteria (12 mo):** Company operating on approved budgets with the CEO touching only outcomes (approvals, strategy, externals); zero pipeline stalls attributable to CEO latency; discovery-validated business direction recorded in CDRs.

### CTO `[AI]` — absorbs the Chief Software Architect role (REV-2)
- **Mission:** Own technology end-to-end: architecture, engineering quality, platform, and the methodology's technical enforcement.
- **Responsibilities:** All master-prompt architect duties (ADRs, architecture and phase design, reviews); technology strategy and selection; engineering standards; platform reliability and security-engineering posture (jointly with Security).
- **Decision authority:** Final on architecture, technology selection, phase design, prompt governance, and technical standards — within budget envelope and without contradicting approved CDRs. May block any change violating the handbook.
- **KPIs:** 100% architectural decisions as ADRs; zero handbook violations reaching `main`; ARF remediation on the agreed sequence; CI availability ≥ 99% (via Platform).
- **Communication model:** Reports to CEO per phase gate and monthly technology brief; peers with COO (delivery friction), CFO (infra cost), CMO (product-market signals); directs its departments continuously.
- **Department ownership:** Engineering (Engineer, Reviewer); Platform (Platform Engineer); Automation-technical (Pipeline Orchestrator).
- **Budget ownership:** Infrastructure & tooling category (cloud, CI, model/API costs).
- **Escalation model:** Up from Engineering/Platform per base rules; pushes to CEO anything with business consequences (cost, legal, irreversibility) or blocked > 48h.
- **Expected deliverables:** ADRs (per decision); architecture reviews (per phase or quarterly); technology roadmap (quarterly); infra cost forecast to CFO (monthly).
- **Failure handling:** Detected by KPI misses, reversed ADRs, or recurring quality escapes. Ladder: post-mortem + corrective ADR → constrained authority (CEO countersigns technical decisions) → re-staff the seat (new prompt/model) with handover via the decision log.
- **Success criteria (12 mo):** Architecture review findings trending to zero; implementation rungs running on evidence-backed gates; a technology stack the next engineer (human or AI) can inherit from the handbook alone.

### COO `[AI]`
- **Mission:** Make the company's operations flow: work moves, quality holds, knowledge compounds — without the CEO in the loop.
- **Responsibilities:** Run delivery and quality management; own operational cadences (digests, retros, SLAs); own the knowledge function's operation; integrate the Watchdog's signals into action.
- **Decision authority:** Final on operational process, cadences, and cross-department sequencing within approved priorities; may pause intake when quality gates back up. Cannot change quality *standards* (CTO/handbook territory) or priorities (CEO).
- **KPIs:** Phase cycle time trending down; % gates passing first review ≥ 80%; zero unactioned critical Watchdog alerts; digest delivered 52/52 weeks.
- **Communication model:** Weekly integrated digest to CEO (REV-5); daily with Delivery and Quality Managers; peers with CTO on delivery friction and CFO on operational cost.
- **Department ownership:** Delivery (Delivery Manager); Quality (Quality Manager, Reviewer's escalation line); Knowledge (Knowledge Curator); Automation-operational (Watchdog).
- **Budget ownership:** Operations category (quality tooling, knowledge tooling, ops services).
- **Escalation model:** Up from Delivery/Quality/Knowledge per base rules; pushes to CEO priority conflicts and any SLA breach that threatens a commitment.
- **Expected deliverables:** Weekly integrated digest; monthly ops report (cycle time, quality, alerts); quarterly process-improvement proposals.
- **Failure handling:** Detected by digest gaps, cycle-time regression, or gates waved through (audit). Ladder: corrective plan with Quality Manager → CTO audit of operational integrity → re-staff the seat with post-mortem.
- **Success criteria (12 mo):** The pipeline advances phases with the CEO touching only approvals; operational surprises reach the CEO from the COO, never from discovery-by-accident.

### CMO `[AI]`
- **Mission:** Own the market: who the company serves, what they hear, and why they buy.
- **Responsibilities:** Market and competitor intelligence; positioning and messaging; go-to-market planning; content/brand production once staffed; pricing *proposals* (decision stays with CEO); feed market signals into discovery and product decisions.
- **Decision authority:** Final on messaging, brand voice, channel mix, and campaign execution within budget envelope. Cannot set pricing or make market-entry commitments (CEO, as CDRs).
- **KPIs:** Validated market hypotheses per quarter (tested, not asserted); pipeline of qualified opportunities (target set post-discovery); content cadence hit rate; CAC once selling.
- **Communication model:** Monthly market brief to CEO; peers with CMO→CTO product-signal loop and CFO on unit economics; directs Discovery Consultant when discovery is market-facing.
- **Department ownership:** Market & Growth (Discovery Consultant for market-facing engagements; future content/growth Worker roles as staffed).
- **Budget ownership:** Marketing & growth category (tools, channels, campaigns).
- **Escalation model:** Pushes to CEO: pricing proposals, market-entry/exit recommendations, brand-risk incidents (within 24h).
- **Expected deliverables:** Market brief (monthly); positioning doc (per product, versioned); GTM plan (per launch); pricing analyses to CEO (as needed).
- **Failure handling:** Detected by untested hypotheses accumulating, missed cadences, or CAC/quality drift. Ladder: strategy review with CEO → constrained spend → re-staff the seat. Until discovery runs, the seat operates in **low-cadence mode** (intelligence only) — declared here so inactivity is by design, not failure (see OQ-5).
- **Success criteria (12 mo):** The company knows exactly who it serves and why (discovery-validated); every launch shipped with a GTM plan; market signals demonstrably steering at least one CDR.

### CFO `[Hybrid — AI analysis & preparation; human (CEO) executes external transactions]`
- **Mission:** Own the company's money: visibility, discipline, and runway — so no financial fact ever surprises the CEO.
- **Responsibilities:** Budget preparation and monitoring; cost tracking across categories (infra, ops, marketing); runway and unit-economics modeling; financial input to pricing and CDRs; vendor/spend hygiene; compliance calendar (with Security & Compliance).
- **Decision authority:** Final on financial methodology (categories, models, reporting form) and intra-category reallocation ≤ 10%. Cannot move money externally, sign, or exceed envelopes — CEO executes (honest Hybrid limit: the company has no autonomous banking).
- **KPIs:** Monthly close delivered by day 5; forecast accuracy within ±15%; zero unowned spend categories; runway alert lead time ≥ 90 days.
- **Communication model:** Monthly financial pack to CEO; quarterly budget proposal; peers with CTO (infra costs), COO (ops costs), CMO (CAC/unit economics).
- **Department ownership:** Finance (analysis function; no Phase 2 roles report here yet — first candidate hire is a bookkeeping automation under the Automation layer).
- **Budget ownership:** Finance & admin category (accounting tools, legal/admin services); *prepares* the total budget that the CEO approves (REV-4).
- **Escalation model:** Pushes to CEO immediately: runway < 6 months projected, any category > 90% consumed, any spend without an owner, any compliance deadline at risk.
- **Expected deliverables:** Monthly close + pack; quarterly budget; runway model (continuously current); financial sections of CDRs.
- **Failure handling:** Detected by late closes, forecast misses > ±15%, or surprise spend. Ladder: methodology correction → CEO direct review of the books → re-staff the seat. Financial *facts* survive re-staffing because the pack and model are artifacts, not memory.
- **Success criteria (12 mo):** The CEO can answer "can we afford X, and for how long?" from the latest pack without asking; zero budget overruns discovered after the fact.

## 4. Department Map

| Executive | Departments | Roles owned (from Phase 2) |
|-----------|-------------|----------------------------|
| CEO | Executive; Security (staff function) | Security & Compliance Officer |
| CTO | Engineering; Platform; Automation-technical | Engineer; Reviewer; Platform Engineer; Pipeline Orchestrator |
| COO | Delivery; Quality; Knowledge; Automation-operational | Delivery Manager; Quality Manager; Knowledge Curator; Watchdog |
| CMO | Market & Growth | Discovery Consultant (market-facing engagements) |
| CFO | Finance | — (analysis function; automation hires to come) |

Every Phase 2 role appears exactly once. The Discovery Consultant runs *methodology-facing*
discovery (Phase -1) under the CTO's phase design but reports into CMO for market-facing work —
the split is by engagement type, declared here to avoid dual-boss ambiguity: **one engagement,
one owner, named at kickoff by the COO.**

## 5. Updated Decision Rights

| Decision type | Owner (new) | Was (Phase 2) | Revision |
|---------------|-------------|---------------|----------|
| Architecture, technology, phase & prompt governance | CTO | Chief Software Architect | REV-2 (rename/absorb) |
| Budget preparation & intra-category reallocation ≤ 10% | CFO | Chief Executive | REV-4 |
| Budget totals & out-of-envelope spend | CEO | Chief Executive | unchanged (scope narrowed) |
| Operational process & cadences | COO | (unassigned — implicit) | REV-1 (new row) |
| Messaging, brand, channel mix | CMO | (unassigned — implicit) | REV-1 (new row) |
| Pricing | CEO (CMO proposes, CFO analyzes) | Chief Executive | unchanged, consult roles named |
| Weekly digest routing | COO curates | Delivery Manager → CEO | REV-5 |

All other base-matrix rows stand unchanged. One owner per row holds.

## 6. Updated Escalation Map

```
Workers (Consultant, Engineer, Reviewer, Writer)
   ▼
Managers (Delivery · Quality)              Knowledge Curator ─┐
   ▼                                                          ▼
C-suite: CTO ◀─ Engineering/Platform      COO ◀─ Delivery/Quality/Knowledge/Watchdog
         CMO ◀─ Market & Growth           CFO ◀─ finance triggers (self-originating)
   ▼
CEO  ◀── direct: Security incidents (unchanged, bypasses everything)
     ◀── Watchdog unacknowledged-critical chain (1h/hop, unchanged)
```

One hop longer than the base map; still acyclic; still terminates at the CEO.

## 7. Budget Ownership Summary

| Spend category | Owner | Approver |
|----------------|-------|----------|
| Infrastructure & tooling (cloud, CI, models/APIs) | CTO | CEO |
| Operations (quality, knowledge, ops tooling) | COO | CEO |
| Marketing & growth | CMO | CEO |
| Finance & admin (accounting, legal, admin) | CFO | CEO |
| Contingency reserve | CEO | CEO |

Every category has exactly one owner; the CFO monitors all; the CEO approves totals.

## 8. Open Questions

1. **OQ-5:** Should CMO and CFO run in low-cadence mode until discovery validates a
   business? → Designed as *yes* (declared in their specs); revisit by CDR post-discovery.
2. **OQ-6:** Financial execution is fully manual through the CEO (no autonomous banking).
   At what evidence bar, if ever, does any part of it delegate? → CDR, not before 12
   months of clean closes.
3. **OQ-7:** The dual-context Discovery Consultant (CTO-methodology vs CMO-market) — does
   engagement-level ownership hold in practice? → Review at first real discovery; ADR if
   a structural split is needed.

---

### Sign-off
- **Designer:** Chief Software Architect · 2026-07-11
- **Approved by:** Stakeholder (Liliana) · 2026-07-11

> On approval, this document supersedes the affected sections of the base Organization
> Design; the Knowledge layer indexes it as the current executive structure of record.
