# Architecture Review Report

**Project:** ContentOS
**Reviewer:** Principal Software Architect
**Date:** 2026-07-11
**Scope:** The complete project — handbook, decisions, phases, prompts, orchestrator, manifests. No product code exists yet; the review covers the framework itself.
**Status:** Approved

---

## 1. Executive Summary

ContentOS at this stage is a governance framework: an Engineering Handbook (20
foundations), two governing prompts, a phase pipeline with a gate-enforcing orchestrator,
and an append-only decision log. The documented design is coherent and internally
consistent — the links check clean, the decisions are recorded, and the methodology is
enforced mechanically where it is enforced at all.

The dominant risk is a **gap between what the documents promise and what any machinery
delivers**. The single most severe finding is that the project is **not under version
control**: every strategy in the handbook — branching, review, releases, append-only
decisions, "git remembers" — presupposes git, and none of it is currently possible. The
second systemic weakness is that the quality gates are **self-attested**: the orchestrator
verifies bookkeeping (checkboxes), not evidence, and no automation runs any documented
check.

**Verdict:** sound design, unenforced reality. The framework is one `git init`, one CI
pipeline, and one state-isolation decision away from deserving the trust its documents
claim. Nothing found invalidates the architecture; everything found is about making it
real.

## 2. Review Scope & Method

All nine lenses from [REVIEW-CHECKLIST.md](../phases/phase-1-architecture-review/REVIEW-CHECKLIST.md)
were applied to every file in the repository (36 files: root docs, `docs/`, `phases/`,
`prompts/`, `orchestrator/`). Evidence was gathered by direct inspection and by executing
the orchestrator. **Not assessable:** runtime behavior of AI-driven phases (none has been
run against a real project yet) and any product code (none exists — by design, per the
methodology).

## 3. Findings

### ARF-01 — The project is not under version control `[Severity: Critical]`
- **Lens:** Single points of failure
- **Evidence:** `git rev-parse` fails at the repo root. No `.git`, no remote, no history.
- **Impact:** The entire governance model is unexecutable: no branches
  ([branch-strategy](../docs/foundation/branch-strategy.md)), no reviewed PRs
  ([review-process](../docs/foundation/review-process.md)), no tags
  ([versioning](../docs/foundation/versioning-strategy.md)), no append-only guarantee for
  decisions, no rollback, no backup. One disk failure erases the company's foundation.
  [coding-standards](../docs/foundation/coding-standards.md) says "delete it — git
  remembers"; today, nothing remembers.
- **Recommendation:** Initialize git immediately, make the initial commit the tagged
  baseline, and add a remote. Vehicle: task (with a CDR if a hosting provider is chosen).

### ARF-02 — Documented quality gates have no automation behind them `[Severity: High]`
- **Lens:** Missing automation
- **Evidence:** [quality-standards.md](../docs/foundation/quality-standards.md) states the
  gate "is enforced by CI, not by goodwill" — no CI exists (`.github/` absent). The link
  checker that has validated the handbook is an ad-hoc snippet re-typed per session, not a
  committed script in `scripts/`. Manifests (`pipeline.json`, `phase.json`) have no schema
  validation; a typo in a criterion ID fails silently.
- **Impact:** Every documented check relies on someone remembering. The handbook's central
  promise — gates that cannot be skipped — is currently goodwill.
- **Recommendation:** Commit the checks as scripts (`scripts/check-links`,
  `scripts/validate-manifests`) and wire a CI workflow that runs them plus the orchestrator
  gate test on every change. Vehicle: SPEC.

### ARF-03 — Orchestrator state couples framework to a single project instance `[Severity: High]`
- **Lens:** Scalability problems
- **Evidence:** `orchestrator/.state.json` lives inside the framework directory
  ([contentos.py:34](../orchestrator/contentos.py)). One clone = one project. No locking
  against concurrent writes; state is silently overwritten.
- **Impact:** ContentOS claims to be "adaptable to any project," but running two projects
  requires two copies of the framework. Framework upgrades and project state cannot evolve
  independently — the exact coupling the master prompt forbids.
- **Recommendation:** Separate framework from instance: state lives in the *project's*
  workspace, selected via argument or environment, with per-project artifact namespacing.
  Vehicle: ADR.

### ARF-04 — Gate checks are self-attested, not evidenced `[Severity: High]`
- **Lens:** Weak architecture
- **Evidence:** `contentos.py check <id>` flips a boolean. Nothing links a check to the
  artifact, review, or run that satisfied it; `approve` records neither who nor when.
- **Impact:** The gate verifies that boxes were ticked, not that work happened. An agent
  (or a hurried human) can mark all nine self-review checks in ten seconds and advance —
  the exact failure mode the Self-Review exists to prevent (ADR-0002).
- **Recommendation:** Attach evidence to checks (`check <id> --evidence <path|url>`) and
  record actor + timestamp on every state change. Vehicle: SPEC, with an ADR for the
  evidence model.

### ARF-05 — No audit trail on workflow state `[Severity: Medium]`
- **Lens:** Missing monitoring
- **Evidence:** `.state.json` holds only the current snapshot. Transitions overwrite;
  there is no log of who checked, unchecked, approved, or advanced, or when.
- **Impact:** "Every workflow must be observable" (master prompt) is violated by the
  framework's own workflow. Disputes ("who approved this?") are unanswerable.
- **Recommendation:** Append-only event log (`.state.log` or events in git history once
  ARF-01 lands) written by every orchestrator command. Vehicle: SPEC (can merge with
  ARF-04).

### ARF-06 — Duplicated sources of truth for pipeline order and self-review checks `[Severity: Medium]`
- **Lens:** Hidden complexity
- **Evidence:** Phase order exists twice: the authoritative `pipeline.json` array *and*
  each manifest's hand-maintained `next` field (updating Phase -1's `next` for this phase
  was a manual, forgettable step). The nine self-review checks exist twice: as data in
  `pipeline.json` and as a Markdown table in [self-review.md](../prompts/self-review.md).
- **Impact:** Drift is a matter of time; whichever copy is stale will mislead either the
  human or the machine.
- **Recommendation:** Drop `next` from manifests (derive from pipeline order) and generate
  the self-review table from `pipeline.json` (or validate their equality in ARF-02's CI).
  Vehicle: task + one-line ADR note.

### ARF-07 — No abstraction between the orchestrator and AI execution `[Severity: Medium]`
- **Lens:** Missing abstractions
- **Evidence:** "Load the master prompt, layer the phase prompt, run the script" is a
  convention documented in READMEs — no manifest field or runner step represents *how* a
  phase is executed, by which model, or with which inputs. The orchestrator gates but never
  invokes.
- **Impact:** Nothing enforces that the governing prompts were actually loaded (tribal
  knowledge); swapping models/providers has no defined seam; phase execution cannot be
  automated later without retrofitting — blocking the Automate rung this methodology aims
  for. No retry semantics exist for phase execution, violating "every automation must
  support retries."
- **Recommendation:** Define an execution contract in `phase.json` (inputs, prompts,
  expected artifact, retry policy) now, even while execution stays manual. Vehicle: ADR.

### ARF-08 — No license or legal posture `[Severity: Medium]`
- **Lens:** Missing documentation
- **Evidence:** No `LICENSE` file; the root README omits the License section that
  [readme-template.md](../docs/templates/readme-template.md) requires; no CDR records the
  intended posture (proprietary? open-core?).
- **Impact:** Legally ambiguous the moment a second contributor or customer touches it;
  violates the handbook's own README standard.
- **Recommendation:** Decide the posture and add `LICENSE`. Vehicle: CDR.

### ARF-09 — Orchestrator is a single module accreting concerns `[Severity: Low]`
- **Lens:** Poor modularization
- **Evidence:** [contentos.py](../orchestrator/contentos.py) holds CLI parsing, state IO,
  gate logic, and manifest loading in one file. Gate logic (`gate_passes`,
  `required_criteria`) is only testable by driving the CLI.
- **Impact:** Acceptable at ~170 lines, but each coming feature (evidence, audit log,
  multi-project) lands in the same file; "independently testable" already strains.
- **Recommendation:** When ARF-03/04/05 are implemented, split into `state`, `gates`, and
  `cli` units with direct tests. Vehicle: fold into ARF-04's SPEC.

## 4. Findings Summary

| ID | Title | Lens | Severity | Vehicle |
|----|-------|------|----------|---------|
| ARF-01 | Not under version control | SPOF | **Critical** | Task (+CDR for hosting) |
| ARF-02 | Gates documented, nothing runs them | Missing automation | **High** | SPEC |
| ARF-03 | State couples framework to one project | Scalability | **High** | ADR |
| ARF-04 | Checks are self-attested, no evidence | Weak architecture | **High** | SPEC + ADR |
| ARF-05 | No audit trail of state changes | Missing monitoring | Medium | SPEC (merge w/ ARF-04) |
| ARF-06 | Duplicated order & checks (drift) | Hidden complexity | Medium | Task + ADR note |
| ARF-07 | No AI-execution abstraction | Missing abstractions | Medium | ADR |
| ARF-08 | No license / legal posture | Missing documentation | Medium | CDR |
| ARF-09 | Orchestrator module accreting concerns | Poor modularization | Low | Fold into ARF-04 SPEC |

## 5. Clean Lenses

None. All nine lenses produced at least one finding — expected and healthy for a
framework this young whose implementation rung has not begun.

## 6. Systemic Observations

1. **Documentation outruns enforcement.** The handbook promises mechanical guarantees
   (CI, gates, append-only) that only exist as prose. This is the root of ARF-01, -02,
   -04, -05. It is also the correct *order* — document before implement — provided the
   enforcement now follows before any product code does.
2. **Framework and instance are not yet distinct concepts.** State location, artifact
   paths, and approvals all assume "the one project on this machine" (ARF-03, -05).
   Making that boundary explicit is the single decision that unlocks "reusable for any
   project."
3. **The human is the only integration.** Prompt loading, check marking, and approval are
   all manual conventions (ARF-04, -07). Fine for now; fatal for the Automate and
   Autonomize rungs unless the seams are defined early.

## 7. Recommended Sequence

1. **ARF-01** — `git init`, baseline commit, remote. Everything else gains history and
   reversibility from this moment; zero design work needed.
2. **ARF-02** — commit the check scripts and CI. Cheap, and it locks the handbook's
   promises before more documents accrete.
3. **ARF-03** — the framework/instance ADR. Decides where state and artifacts live before
   any real project runs Phase -1.
4. **ARF-04 + ARF-05 (+ ARF-09)** — one SPEC: evidenced checks, actor+timestamp, event
   log, and the module split that implements them.
5. **ARF-06** — dedupe order and checks once CI (ARF-02) can validate equivalence.
6. **ARF-07** — the execution-contract ADR, before Phase 2+ multiplies manual conventions.
7. **ARF-08** — the license CDR, before any external contribution or customer contact.

---

### Sign-off
- **Reviewer:** Principal Software Architect · 2026-07-11
- **Approved by:** Stakeholder (Liliana) · 2026-07-11

> This report changes nothing by itself — it exists to make the next changes deliberate.
