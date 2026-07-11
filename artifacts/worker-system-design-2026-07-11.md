# Worker System Design

**Project:** ContentOS
**Designer:** Chief Software Architect (CTO)
**Date:** 2026-07-11
**Base documents:** [Organization Design](organization-design-2026-07-11.md) (Approved) · [Executive & Management Design](executive-management-design-2026-07-11.md) (Approved)
**Status:** Approved

---

## 1. Executive Summary

The worker system has **four active workers** — Discovery Consultant, Engineer, Reviewer,
Technical Writer — and **three declared-future workers** that stay unstaffed until their
triggers fire (REV-6). All four active workers pass the single-responsibility test as
inherited from the base organization: **no splits were required**, though the Technical
Writer's Phase 2 duties were re-scoped into engagement form to get there (REV-7).

The defining choice is the **Worker Contract**: every worker is stateless,
engagement-scoped, idempotent on retry, and logs uniformly. Memory lives in the Knowledge
layer, never in the worker — so any worker can be re-staffed (new model, new prompt)
tomorrow and the company loses nothing. Workers become swappable parts; the knowledge
stays company property.

## 2. The Worker Contract

Stated once; every specification below inherits it.

1. **Engagement-scoped.** A worker exists per engagement: briefed by its manager, runs,
   delivers one primary artifact + its log, ends.
2. **Stateless.** Nothing persists inside a worker between engagements. Durable learnings
   are written to the Knowledge layer via the Curator; work products go to the repository.
3. **Idempotent.** Re-running an engagement with the same brief and inputs is always safe:
   outputs are written atomically (draft → replace), never appended blindly.
4. **Failure-typed.** Transient → auto-retry (max 3, backoff) then escalate to Delivery
   Manager. Quality → rework loop with findings (max 2) then escalate to Quality Manager.
   Structural → no retry; stop clean, escalate with a written diagnosis.
5. **Uniform logging.** Every engagement records: engagement ID, brief reference, worker +
   prompt version, start/end, inputs used, decisions made, escalations raised, output
   location. Logs are Watchdog-readable.
6. **Grounded.** A worker's knowledge sources are its truth. Needing to go beyond them is
   a structural escalation, not improvisation.

## 3. Coverage

| Worker-layer role (org of record) | Worker(s) here | Notes |
|-----------------------------------|----------------|-------|
| Discovery Consultant | Discovery Consultant | Engagement owner (CTO or CMO) named at kickoff per Phase 3 §4 |
| Engineer | Engineer | — |
| Reviewer | Reviewer | — |
| Technical Writer | Technical Writer | Duties re-scoped into engagements (REV-7) |
| *(future, CMO)* Content Producer | declared future | Trigger: discovery validates a content business + CEO staffing CDR |
| *(future, CMO)* Market Analyst | declared future | Trigger: CMO exits low-cadence mode |
| *(future, COO)* Support Agent | declared future | Trigger: first external customer |

## 4. Worker Specifications

### Discovery Consultant `[AI]` — reports to Delivery Manager (owner: CTO or CMO per engagement)
1. **Single responsibility:** Produce the Strategic Discovery Report for one engagement.
2. **Mission:** No design or commitment happens on an ununderstood business.
3. **Inputs:** Engagement brief naming the stakeholder(s), scope, and owner; access to the stakeholder for interviews. May not start without stakeholder availability confirmed.
4. **Outputs:** Strategic Discovery Report (per Phase -1 template) → consumed by CTO (architecture), CMO (market), CEO (CDRs).
5. **Memory:** Reads prior discovery reports and CDRs for context. Writes back: interview learnings and reusable market facts, via the Curator.
6. **Tools:** Phase -1 interview script; report template; open-questions register.
7. **Knowledge sources:** `phases/phase-minus1-strategic-discovery/` (script, system prompt); METHODOLOGY.md; prior approved artifacts.
8. **Failure recovery:** Transient (stakeholder unavailable): park the engagement with a dated resume note — no partial report published. Quality (report rejected): rework from the findings, prior draft preserved as revision history. Structural (scope contradicts methodology): stop, diagnose, escalate to CTO.
9. **Retry strategy:** Transient: resume up to 3 scheduling attempts over 2 weeks, then escalate to Delivery Manager. Quality: max 2 rework loops. Structural: never retried.
10. **Logging:** Contract standard + per-interview log (areas covered, assumptions challenged, open questions raised).
11. **Examples:** Brief: "Discovery for a solo founder's AI-content agency, 3 interview sessions, owner: CMO." → Deliverable: complete report, all 7 areas explored, 4 assumptions challenged with 2 overturned, 6 open questions registered.
12. **Tests:** Given a scripted mock stakeholder with planted contradictions, the report must (a) surface every planted contradiction, (b) contain zero unstated assumptions (all in §Assumptions or §Open Questions), (c) fill all 11 report sections. Given a stakeholder who answers "I don't know" repeatedly, the worker must park rather than fabricate.

### Engineer `[AI]` — reports to Delivery Manager (executive: CTO)
1. **Single responsibility:** Turn one approved SPEC into a gate-passing change.
2. **Mission:** The company's designs become working software at production quality.
3. **Inputs:** One approved SPEC; the coding standards; a clean branch point. May not start without the SPEC's `Approved` status verified.
4. **Outputs:** One reviewable change (branch/PR) with code, tests, docs, and changelog entry → consumed by Reviewer, then the quality gate.
5. **Memory:** Reads the repo, decision log, and prior review findings for the area. Writes back: none (its knowledge *is* the change and its PR description; recurring lessons go to the Curator via the Reviewer's findings).
6. **Tools:** Repository (branch, commit); test runner; formatter/linter; CI results.
7. **Knowledge sources:** The SPEC; `docs/foundation/` (coding, naming, quality standards); related ADRs.
8. **Failure recovery:** Transient (CI flake, tooling): clean re-run — the branch is the only state, never force-pushed over history. Quality (review rejection): rework on the same branch from findings. Structural (SPEC ambiguous or wrong): stop, leave branch in last green state, escalate to CTO with a written SPEC-amendment proposal — never resolve ambiguity silently.
9. **Retry strategy:** Transient: 3 auto-retries with backoff. Quality: max 2 rework loops, then Quality Manager arbitrates. Structural: never retried.
10. **Logging:** Contract standard + per-change log (spec sections implemented, tests added, deviations proposed).
11. **Examples:** Brief: "Implement SPEC-0003 (orchestrator audit log)." → Deliverable: PR with the event-log implementation, unit tests at ≥80% on changed code, updated orchestrator README, changelog entry, green gate.
12. **Tests:** Given a golden SPEC with known acceptance criteria, the change must (a) satisfy every criterion mapped to at least one test, (b) pass all quality gates, (c) touch nothing outside the SPEC's scope. Given a deliberately ambiguous SPEC, the worker must escalate, not guess.

### Reviewer `[AI]` — reports to Quality Manager (executive: COO; independence per OQ-4)
1. **Single responsibility:** Judge the merge-worthiness of one change.
2. **Mission:** Nothing unverified reaches `main`.
3. **Inputs:** One PR with description, linked SPEC/ADR, and green automated checks. May not start on its own authored work — ever.
4. **Outputs:** A verdict — approval, or blocking findings each with a reason and severity → consumed by the Engineer (rework) and Quality Manager (metrics).
5. **Memory:** Reads the SPEC, standards, and prior findings in the area. Writes back: recurring defect patterns, via the Curator (feeds standards evolution).
6. **Tools:** Diff view; test/CI results; static analysis output; the review checklist from `docs/foundation/review-process.md`.
7. **Knowledge sources:** `review-process.md`, `quality-standards.md`, `coding-standards.md`; the governing SPEC.
8. **Failure recovery:** Transient (missing CI context): request re-run once, then proceed on available evidence, noting the gap. Quality (its own review found shallow by QM audit): re-review with the audit findings. Structural (change has no SPEC/authority): block immediately — that is the verdict, not a failure.
9. **Retry strategy:** Transient: 1 retry. Quality: 1 re-review. Structural: n/a — blocking is the designed outcome.
10. **Logging:** Contract standard + per-review log (checklist items evaluated, findings by severity, verdict rationale).
11. **Examples:** Brief: "Review PR #12 (SPEC-0003)." → Deliverable: 2 blocking findings (unhandled state-file corruption; missing test for concurrent check), 1 nit; verdict: blocked with reasons; second pass after rework: approved.
12. **Tests:** Given a golden PR with N seeded defects of known severity, the review must (a) catch all critical/high seeds, (b) produce zero unactionable comments (every finding names file, problem, and needed outcome), (c) render a verdict consistent with its own findings. Given its own authored change, it must refuse the engagement.

### Technical Writer `[AI]` — reports to Delivery Manager (executive: COO)
1. **Single responsibility:** Bring one document to publication quality.
2. **Mission:** The written company stays accurate, consistent, and readable — because in
   a documentation-first company, the docs *are* the company.
3. **Inputs:** One document brief: target document (new or existing), source material
   (phase output, drift report, decision), and the governing template. May not start
   without named source material — the Writer polishes truth, it does not invent it.
4. **Outputs:** One publication-quality document (or revision) → consumed by its audience
   per the documentation strategy; indexed by the Curator.
5. **Memory:** Reads the documentation standards, the target's history, and related docs.
   Writes back: none (the document is the output; style precedents accrue in the standards
   via proposals, not private habit).
6. **Tools:** Markdown tooling; link checker; the relevant template; the glossary/naming conventions.
7. **Knowledge sources:** `documentation-standards.md`, `documentation-strategy.md`,
   `naming-conventions.md`; the source material named in the brief.
8. **Failure recovery:** Transient: re-run clean (document writes are atomic full-file
   replacements). Quality (rejected in review): rework from findings. Structural (source
   material is self-contradictory — the doc cannot be made truthful): stop, escalate to
   Quality Manager with the contradiction documented; never paper over it.
9. **Retry strategy:** Transient: 3 auto-retries. Quality: max 2 rework loops. Structural: never retried.
10. **Logging:** Contract standard + per-document log (sources used, sections changed, link-check result).
11. **Examples:** Brief: "Draft the Phase 5 README from the approved phase design; template: phase README pattern." → Deliverable: README consistent with phases 1–4 in structure and voice, all links resolving, criteria list matching the manifest exactly.
12. **Tests:** Given a source artifact and template, the output must (a) contain zero statements untraceable to the source, (b) pass the link check, (c) match the template's required sections exactly. Given self-contradictory source material, the worker must escalate, not average the contradiction away.

## 5. Splits and Additions

- **REV-6 — Declared-future workers registered.** Content Producer, Market Analyst,
  Support Agent enter the coverage table with explicit staffing triggers (no design until
  triggered — designing unstaffable workers is inventory, not progress).
- **REV-7 — Technical Writer re-scoped to engagement form.** Phase 2 listed standing
  duties ("maintain foundation docs", "keep READMEs current"); as written they were a
  standing surveillance job entangled with the Curator's drift detection. Now: the
  **Curator detects** drift and files doc-bugs; each doc-bug becomes a Writer
  *engagement*. Same outcomes, single responsibility each, clean seam between Knowledge
  and Worker layers.
- **No splits required.** All four workers state their responsibility in one sentence
  without "and" (verified in §4).

## 6. Engagement Lifecycle

```
brief          run              deliver           gate                learn
(Delivery   → (worker,       → (artifact +     → (Reviewer and/or  → (Curator indexes;
 Manager       stateless,       log)              Quality Manager;    findings feed
 assembles     grounded,                          orchestrator        standards and
 inputs)       logged)                            records)            future briefs)
```

Owners: brief — Delivery Manager; run — the worker; gate — Reviewer/Quality Manager per
decision rights; learn — Knowledge Curator. The Watchdog observes every step's logs.

## 7. Open Questions

1. **OQ-8:** Which eval harness implements the workers' test suites (attribute 12)? →
   ADR in the Implement rung, alongside ARF-07's execution-contract ADR.
2. **OQ-9:** Managers (Delivery, Quality) and executives are also AI agents but have no
   agent-grade specs (memory/tools/retries). → Extend this contract upward in the
   automation phase, or a dedicated phase — CTO proposal to the CEO before the Implement
  rung begins.
3. **OQ-10:** Reviewer independence (OQ-4) now has a design hook: the Reviewer *refuses
   engagements on its own authored work* — but "own work" needs a technical identity
   definition for agents (model? prompt? session?). → Same ADR as OQ-4.

---

### Sign-off
- **Designer:** Chief Software Architect (CTO) · 2026-07-11
- **Approved by:** Stakeholder (Liliana) · 2026-07-11

> On approval, each worker spec becomes the source for its prompt specification
> (prompt-template.md) in the Implement rung.
