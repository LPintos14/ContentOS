# Knowledge System Design

**Project:** ContentOS
**Designer:** Chief Software Architect (CTO)
**Date:** 2026-07-11
**Base documents:** [Workflow Engine](workflow-engine-design-2026-07-11.md) · [Worker System](worker-system-design-2026-07-11.md) (Approved) · the foundation (`docs/`, `decisions/`, `templates/`, `prompts/`) absorbed by reference
**Status:** Approved

---

## 1. Executive Summary

The knowledge system organizes everything the company knows into **four tiers** —
Canonical, Operational, Episodic, Distilled — with one home and one owner per knowledge
type. Most of the raw material already exists (the handbook, decision logs, templates,
prompts, artifact index, and the engine's event log); this design **absorbs it by
reference** and adds the four pieces no earlier phase owned: **memory tiers with
Curator-mediated writes, bounded context assembly, question-routed search, and a closed
learning loop**.

The defining choice: **knowledge flows downward in trust and upward in volume**. Episodic
events (thousands) distill into learnings (dozens, REV-9), and learnings harden into
canonical standards (few) only through governed proposals — never silent edits. Storage
that cannot name how it changes future behavior was rejected as a graveyard.

## 2. The Tier Model

| Tier | Nature | Mutability | Owner |
|------|--------|------------|-------|
| **Canonical** | How we work; what we decided | Foundation: living, reviewed · Decisions: append-only | CTO (handbook) / decision owners |
| **Operational** | What we're building and have built | Versioned, supersedable | Producing roles; Curator indexes |
| **Episodic** | What happened | Append-only, high-volume | The engine (writes) / Watchdog (reads) |
| **Distilled** | What we learned | Curated, revisable, source-cited | Knowledge Curator |

Trust flows down (canonical outranks a learning; a learning outranks one episode).
Volume flows up (few standards, many events). Promotion between tiers is always a
**governed act**: distillation (episodic → distilled) is the Curator's job; hardening
(distilled → canonical) requires the normal review process plus the owning role.

## 3. Knowledge Base (taxonomy)

| Knowledge type | Tier | Home | Owner | Lifecycle |
|----------------|------|------|-------|-----------|
| Methodology & handbook | Canonical | `METHODOLOGY.md`, `docs/foundation/` | CTO | Living, reviewed |
| ADRs / CDRs | Canonical | `docs/decisions/adr/`, `cdr/` | CTO / CEO | Append-only, superseded |
| Phase definitions | Canonical | `phases/*/` | CTO | Versioned in manifests |
| Governing & phase prompts | Operational | `prompts/`, `phases/*/SYSTEM-PROMPT.md` | CTO | SemVer per prompt spec |
| SPECs | Operational | `specs/` | Owning role | Supersedable |
| Phase artifacts (designs, reports) | Operational | `artifacts/` + index | Producing role; Curator indexes | Dated, statused, supersedable |
| Templates | Operational | `docs/templates/`, phase `REPORT-TEMPLATE.md`s | CTO | Living, reviewed |
| Event log | Episodic | Engine's append-only log (REV-8; storage per OQ-11) | Engine writes; nobody edits | Forever (compacted, §11) |
| Engagement logs | Episodic | Attached to tasks, referenced by events | Workers write | Retained with their artifact |
| Review findings | Episodic | In-PR + `gate.*` events | Reviewer | Retained; patterns distilled |
| **Learnings register** (REV-9) | Distilled | `artifacts/learnings/` (design; created at Implement) | Knowledge Curator | Curated, source-cited, revisable |
| Post-mortems | Distilled | Learnings register (typed entry) | Failure's owning manager | Curated, source-cited |
| Session/agent memory (cross-session context) | Distilled | Curator-managed notes, indexed | Knowledge Curator | Pruned on staleness |

Completeness rule: any new knowledge type must be added to this table (a one-row change
through review) before its first artifact lands — homeless knowledge is rejected at the gate.

## 4. Documentation

The docs-as-code foundation ([strategy](../docs/foundation/documentation-strategy.md),
[standards](../docs/foundation/documentation-standards.md)) governs the Canonical and
Operational tiers unchanged — this design adds no second documentation regime. Gaps this
design closes: the **artifact index** (already live) is declared the Operational tier's
master index; drift detection (Curator) + doc-bug engagements (Writer) are its
maintenance mechanism, as settled in REV-7.

## 5. Memory

Workers are stateless (Worker Contract); memory is this system. Two moments matter:

- **Engagement start — working memory assembly** (see §10): the brief names its knowledge
  sources; the worker loads them in tier order. Working memory is *ephemeral by design* —
  discarded at engagement end; anything worth keeping must be written back explicitly.
- **Engagement end — write-back:** the worker's log and artifact are automatic
  (Operational/Episodic). Anything aimed at *shared* knowledge — a learning, a reusable
  fact, a pattern — is a **proposal to the Curator**, who places it (accept into the
  register, merge with an existing entry, or decline with reason). Workers never write
  directly into shared stores; that is how taxonomies rot.

Reads are open to every role; only shared writes are mediated.

## 6. Decision Records

ADR/CDR mechanics are settled (foundation + ADR-0001/0002). This design adds the
**linkage discipline**:

- Every decision names the artifacts it governs (`Related` field — already in templates).
- Every artifact names its governing decisions (header `Base documents` / `Related`).
- Every `correction` or gate event that hinges on a decision carries its ID in `cause`.
- Navigation contract: from any point, a reader reaches **why** (decision) ↔ **what**
  (artifact) ↔ **when/who** (events) in ≤ 2 links. The Curator audits this quarterly on a
  sample; broken chains are doc-bugs.

## 7. Versioning

By reference to the [versioning strategy](../docs/foundation/versioning-strategy.md), per
tier: Canonical — git history + supersession chains (decisions); Operational — dated
filenames + `Status` + the index's *current of record* column (mechanics: a superseded
artifact gains `Superseded by` in its header **and** its index row, same change);
prompts — SemVer with in-file changelogs; Episodic — never versioned, only appended;
Distilled — entries carry revision history inline (a learning that changed is a learning
whose evidence changed; the trail stays).

## 8. Templates

Registry = the [handbook's template section](../docs/README.md) (5 company templates) +
each phase's `REPORT-TEMPLATE.md` (9 phase templates to date). Owner: CTO; evolution
through review like any foundation change. New rule from this design: **a template change
propagates forward only** — existing artifacts are never retrofitted, so template history
explains artifact-shape differences (record once here, not per artifact).

## 9. Prompt Library

Prompt classes and alteration rights:

| Class | Examples | Change control |
|-------|----------|----------------|
| Governing | master prompt, self-review | CTO authors; CEO approves (they define the company's mind) |
| Phase | each phase's SYSTEM-PROMPT | CTO; normal review |
| Worker (future, from Phase 4 specs) | Engineer, Reviewer prompts | CTO; **eval-gated** — a change ships only if the worker's acceptance tests (attribute 12) still pass |
| Task-local | one-off brief instructions | Delivery Manager; live inside the brief, never promoted silently |

All prompts follow the [prompt template](../docs/templates/prompt-template.md) (versioned,
evaluated). The library's index is the `prompts/README.md` + phase manifests — one home,
already live.

## 10. Context Management

The per-engagement context budget — the anti-"load everything" design:

1. **Assembly order (fixed):** ① the brief (always, whole) → ② canonical governors named
   by the brief (the specific standards/decisions, not the whole handbook) → ③ operational
   inputs (the SPEC/artifact being worked) → ④ distilled learnings tagged to this work
   type → ⑤ episodic context *only if the brief names it* (e.g. prior review findings on
   this file).
2. **Relevance rule:** every loaded item must be named by the brief or matched by a
   registered tag. "Might be useful" is not a criterion; the escalation path exists
   precisely so a worker missing context can ask.
3. **Freshness rule:** before relying on a loaded fact about *current state* (an index, a
   status), the worker verifies it against the live source; recalled context is treated
   as a hint, not a fact. Stale-context errors are logged as such and distilled.
4. **Hard budget:** the brief declares its context ceiling; exceeding it forces
   prioritization by tier order (canonical survives first). A brief that cannot fit its
   own required context is a structural escalation — the task is too big.
5. **Deliberately not loaded:** other tasks' working state (isolation by construction),
   the full event log (Watchdog's job, not the worker's), and anything the worker's role
   has no decision rights over.

## 11. Long-term Memory

- **Kept forever:** decisions (append-only), approved artifacts, the learnings register,
  post-mortems — the company's irreplaceable "why".
- **Compacted:** episodic bulk. After distillation cadence passes (below), events older
  than the active horizon are archived to cold storage in replayable form; the engine's
  snapshot-as-cache (REV-8) means hot replay only needs the active horizon. Nothing is
  deleted until its distillation debt is paid — an unreviewed failure log may not be archived.
- **Pruned:** Curator session notes and stale distilled entries whose sources were
  superseded — with a pruning event, so even forgetting is on the record.
- **Cadence:** distillation weekly (Curator); archive quarterly (Platform executes,
  Curator authorizes); linkage audit quarterly (§6).

## 12. Search Strategy

Question-routed, index-first:

| Question type | Route |
|---------------|-------|
| "What governs X?" | Handbook index → the one foundation doc |
| "What did we decide about X, and why?" | ADR/CDR indices → decision → its `Related` links |
| "What is current of record for X?" | Artifact index (status + superseded-by columns) |
| "Has X been tried / what happened?" | Learnings register first; event log via Watchdog second |
| "Who owns X?" | Org design §4 / decision-rights matrix |
| "Where is the work on X?" | Task state via engine `status`; artifacts via index |

Mechanics today: curated indices + naming conventions (kebab-case, dated artifacts, typed
IDs — ARF/REV/OQ/SR/ADR/CDR/SPEC make grep precise) + full-text search as fallback.
**Declared trigger for more:** when either (a) the learnings register exceeds ~200 entries
or (b) routed questions miss > 10% in the Curator's quarterly audit, an ADR evaluates
semantic/embedding search. Not before — index discipline is cheaper than infrastructure.

## 13. Learning Strategy

The closed loop, with owners and cadences:

```
 OBSERVE                DISTILL                 PROPOSE                    OPERATE
 episodic events   →   Curator (weekly):   →   governed changes:      →   better briefs,
 engagement logs       learnings register      standards (CTO/review)     prompts, standards
 review findings       post-mortems            prompts (eval-gated)       feed the next
 gate outcomes         patterns cited          brief templates (DM)       engagement
      ▲                                                                        │
      └────────────────────────── the loop closes ─────────────────────────────┘
```

- **Workers** end every engagement with an optional learning proposal (contract already
  provides the write-back path).
- **Reviewer** patterns (recurring defect classes) are mandatory distillation inputs —
  the third recurrence triggers a standards proposal, matching the engine's escalation
  threshold.
- **Failures** get post-mortems per the executive specs; post-mortems live in the
  register, typed.
- **Autonomization evidence:** the trust gates in the org design (Hybrid → AI shifts)
  consume this register — "two quarters incident-free" is *measured* here, connecting
  learning to the company's autonomy trajectory.
- **The loop's own health** is monitored: distillation backlog and proposal throughput
  are COO metrics; a register nobody reads is detected by the quarterly audit.

## 14. Revisions and Consistency

- **REV-9 — Learnings register created as the Distilled tier's home** (`artifacts/learnings/`
  at Implement), Curator-owned, source-cited, feeding governed proposals. *Touches:* base
  §4 Knowledge Curator spec (its Outputs gain the register — anticipated there as
  "institutional memory"); artifact taxonomy (§3 row).
- **Consistency confirmations:** Worker Contract honored (statelessness preserved; §5 is
  the externalization it demanded; write-mediation matches "learnings via Curator").
  Engine honored (event log stays the episodic system of record per REV-8; nothing here
  edits events; compaction preserves replayability). Decision rights honored (Curator
  owns taxonomy — already its right; standards changes stay with CTO/review; no new
  authorities). Append-only integrity: distillation summarizes with citations, never
  rewrites (self-review lens will re-verify).

## 15. Open Questions

1. **OQ-14:** Learnings register format — one file per learning vs. one indexed register
   file? Affects merge behavior and search. → ADR at Implement (with OQ-11's storage ADR).
2. **OQ-15:** Context budget units — tokens are model-dependent; briefs need a portable
   ceiling (sources count? size?). → ADR at Implement, with the execution-contract work (ARF-07).
3. **OQ-16:** Who audits the Curator? The quarterly audits are Curator-run; its own
   store needs a second pair of eyes. → Proposed: Quality Manager annual audit of the
   register — decide with OQ-9's above-worker-layer specs.

---

### Sign-off
- **Designer:** Chief Software Architect (CTO) · 2026-07-11
- **Approved by:** Stakeholder (Liliana) · 2026-07-11

> On approval, the §3 taxonomy becomes the knowledge map of record, and the Curator's
> operating instructions derive from §§5–13 in the Implement rung.
