# Infrastructure Design

**Project:** ContentOS
**Designer:** Chief Software Architect (CTO)
**Date:** 2026-07-11
**Base documents:** [Knowledge System](knowledge-system-design-2026-07-11.md) · [Workflow Engine](workflow-engine-design-2026-07-11.md) (Approved) · foundation docs (repository structure, configuration, secrets, branch/release) absorbed by reference
**Status:** Approved

---

## 1. Executive Summary

The infrastructure is **git-native and single-platform**: GitHub carries repositories,
CI/CD, access control, and hot backup; the filesystem-in-git carries every knowledge tier;
the event log is the only load-bearing runtime data. Of the 15 components, **nine are
designed-now** and **six are deferred with numeric triggers** (databases, queues, object
storage, managed secrets, semantic search, multi-environment deployment) — the trigger
table in §17 is the standing growth plan.

Commitments this design makes: **RPO ≤ one push (minutes of work at risk), RTO ≤ 1 hour**
for total-machine loss, quarterly-tested. CI becomes the muscle of the quality gates
(ARF-02's enforcement design lives in §11). Proposed and pending ratification:
**GitHub as the consolidated platform (→ ADR-0003 at Implement, answering OQ-3).**

## 2. Platform Stance

**One provider: GitHub** (repos, Actions CI, branch protection, releases, private
storage), plus the local machine as the working environment. Under ASM-3, a second
provider is admitted only by exception-ADR naming the workload GitHub demonstrably cannot
carry. Model/API providers (Anthropic et al.) are workload vendors, not platform — tracked
in the CTO's budget category.

## 3. Repositories — *designed-now*

- **`LPintos14/ContentOS` (private)** — the framework monorepo: methodology, handbook,
  phases, prompts, orchestrator. Exists.
- **One repository per project instance** (`<project>-contentos`), created from the
  framework at instantiation: carries that project's artifacts, state, event log, and
  learnings. This **is** the ARF-03 resolution at infrastructure level (declared REV-10):
  framework and instance separate at the repo boundary; the framework is versioned and
  upgraded independently; instances pin a framework version.
- Access: owner-only today; per-repo collaborator grants when staffing grows (Security
  executes per decision rights).
- **Serves:** framework/instance decoupling (ARF-03); knowledge tier homes.

## 4. Folder Structure — *designed-now*

By reference to [repository-structure.md](../docs/foundation/repository-structure.md),
already live. Additions introduced by approved designs, to land at Implement:
`artifacts/learnings/` (REV-9), `logs/` in instance repos (engine events + engagement
logs, gitignored or committed per OQ-11's ADR), `archives/` for compacted episodic
bundles. No other changes — the structure held through seven phases.

## 5. Configuration — *designed-now*

By reference to [configuration-strategy.md](../docs/foundation/configuration-strategy.md)
(layers: env vars > env files > committed defaults). What actually varies today:
`CONTENTOS_PROJECT_ROOT` (instance selection, ARF-03), model/API keys (secrets, §6),
and CI-mode flags. Validated at orchestrator startup per the strategy; the full variable
census lands in `config/.env.example` at Implement.

## 6. Secrets — *designed-now, trigger for managed service*

Today: **exactly two secret classes** — GitHub auth (already in the OS keychain via
`gh`) and model/API keys (env vars from the keychain; never in repo). Rotation and
incident rules per the strategy; secret scanning in CI (§11). **Trigger:** a second
human, a server-side deployment, or > 5 distinct secrets → ADR for a managed secrets
service. **Serves:** the security officer's zero-committed-secrets KPI.

## 7. Logging — *designed-now*

Three log classes, all structured JSONL, homes per the knowledge taxonomy:

| Class | Home | Retention |
|-------|------|-----------|
| Engine events (system of record) | Instance repo `logs/events/` | Active horizon hot; archived quarterly, forever |
| Engagement logs | Attached to task, referenced by events | With their artifact |
| CI logs | GitHub Actions | Provider default (90d) — verdicts that matter land as events |

**Serves:** REV-8 (event sourcing), Watchdog reads, the learning loop's observe stage.

## 8. Databases — *deferred with trigger*

**Git-as-database today**: JSON manifests + JSONL events + markdown artifacts, all
versioned, replicated, and auditable for free. Honest limits: no concurrent writers, no
queries beyond grep/replay, single-digit-GB comfort zone. **Triggers:** > 3 concurrent
writer roles on one store · event replay > 60s at the active horizon · any relational
query the indices cannot route → ADR (with OQ-11/OQ-14 bundled). **Serves:** every tier,
within measured limits.

## 9. Queues — *deferred with trigger*

The engine's `queued` state + scheduler ordering **is** the queue; it lives in derived
state over the event log. No broker exists or is needed at one-human-plus-agents scale.
**Triggers:** sustained > 20 concurrent tasks · cross-machine workers · sub-minute
scheduling latency requirements → ADR for a real queue. **Serves:** the Workflow Engine's
scheduling design.

## 10. Storage — *designed-now, trigger for object storage*

Hot = the repos (everything current). Cold = quarterly archive bundles (git bundle +
compacted event archives), stored as GitHub release assets on the instance repo — same
provider, offsite by nature. **Trigger:** archives > 2 GB or binary/media artifacts
becoming routine (a content business will do this) → ADR for object storage.
**Serves:** long-term memory §11 of the knowledge design.

## 11. CI/CD — *designed-now* (ARF-02's enforcement)

GitHub Actions, one workflow, on every PR and push to `main`:

| Check | Gate it enforces |
|-------|------------------|
| Internal link check (the ad-hoc script, committed to `scripts/`) | Documentation integrity |
| Manifest schema validation (pipeline + all `phase.json`) | Orchestrator trust |
| Manifest/README criteria-drift check (the SR2-1 class, automated) | ARF-06 |
| Orchestrator gate tests (unit: `gate_passes`, state transitions) | The gate itself |
| Secret scan | Security |
| Markdown/format lint | Standards |
| (When code exists) format, lint, types, tests, coverage ≥ 80% | quality-standards.md |

Merge blocks on any failure; `main` stays releasable (branch protection: PRs only,
checks required). CD today = tagged releases per the release strategy; product CD
activates with §12's trigger. **Serves:** every documented gate gets its named check —
closing ARF-02 by design.

## 12. Deployment — *designed-now for the framework; deferred for product*

Framework "deployment" **is** a git tag + GitHub release (versioning strategy), and
instance repos pinning a framework version — upgrade = a reviewed PR bumping the pin
(REV-10 mechanics). **Trigger for real deployment design:** the first product SPEC with a
running service → staging/production promotion per the release strategy, designed in that
SPEC's ADR set. **Serves:** framework/instance lifecycle.

## 13. Monitoring — *designed-now*

The Watchdog's signals must reach one human cheaply: **critical alerts** (security,
unacked-1h chain, DR failures) → GitHub issue + mobile notification (GitHub app —
no new provider); **routine** → the COO's weekly digest (a committed markdown artifact);
**metrics** → derived from events per the engine's §11 table, rendered into the digest.
Uptime posture: nothing user-facing runs yet, so monitoring watches *work health*
(stalls, gate latency, CI failures), not servers. **Serves:** Watchdog role; CEO's
one-channel review model.

## 14. Testing — *designed-now*

The framework's test pyramid, running in CI (§11):

1. **Static:** schema validation, link check, drift check, lint (exists in ad-hoc form —
   committed at Implement).
2. **Unit:** orchestrator gate logic, state transitions, event replay (ARF-09's module
   split makes these direct).
3. **Behavioral:** golden-pipeline test — a fixture project walks create→brief→run→gate→
   advance and the final state must match the expected event sequence.
4. **Worker evals:** each worker's attribute-12 acceptance cases (OQ-8's harness ADR),
   run on prompt changes (eval-gated per the knowledge design §9).

Coverage per quality-standards.md (≥ 80% changed code) once code lands. **Serves:** the
gates, the Worker Contract, prompt change control.

## 15. Backup — *designed-now*

| What | Mechanism | Frequency | Restore check |
|------|-----------|-----------|---------------|
| All repos (every tier of knowledge) | GitHub remote (hot) | Every push | Implicit (clones) |
| Local uncommitted work | Push discipline: no work sits unpushed overnight (rule) | Daily | — |
| Cold archives | Release assets (§10) | Quarterly | Annual test-restore |
| Full mirror (provider-loss hedge) | `git bundle` of all repos to local + one offline copy | Monthly, scripted | Quarterly, part of DR test |

**Serves:** RPO commitment; provider-loss scenario.

## 16. Disaster Recovery — *designed-now*

| Scenario | RPO | RTO | Path |
|----------|-----|-----|------|
| Machine loss | ≤ last push (≤ 1 day by rule, minutes in practice) | ≤ 1 h | New machine: clone, keychain re-auth, `status` replays state |
| GitHub outage (transient) | 0 | wait | Local work continues; push later — git is distributed |
| GitHub account/provider loss | ≤ 1 month (mirror) | ≤ 1 day | Restore from bundles to new host; ADR for the new platform |
| Event-log corruption | ≤ last verified archive | ≤ 4 h | Security incident per engine §7; replay from archive + git history |
| Secrets compromise | n/a | hours | Rotate all (2 classes today), audit events, post-mortem |

Runbook outline (full runbook = Implement deliverable): detect → declare (event) →
restore per scenario table → verify (replay + link/schema checks green) → post-mortem to
the learnings register. **DR test: quarterly** — machine-loss drill annually at minimum,
mirror-restore check quarterly; results logged as events. Recovery leans on designed
properties (git distribution, event replay), never heroics.

## 17. Scalability Strategy — *the consolidated trigger table*

| Metric (source) | Threshold | Activates | Vehicle |
|-----------------|-----------|-----------|---------|
| Concurrent writers on a store (events) | > 3 | Database | ADR (+OQ-11/14) |
| Event replay at active horizon (engine) | > 60 s | Database/snapshotting | ADR |
| Concurrent tasks sustained (events) | > 20 | Queue broker | ADR |
| Cross-machine workers (org change) | any | Queue + secrets service | ADR |
| Distinct secrets (census) | > 5 | Managed secrets | ADR |
| Second human collaborator (CEO CDR) | any | Secrets + access redesign | ADR |
| Archive size (quarterly job) | > 2 GB | Object storage | ADR |
| Binary/media artifacts routine (CMO work) | any | Object storage + CDN posture | ADR |
| Learnings register (Curator audit) | > 200 entries or > 10% routing misses | Semantic search | ADR (knowledge §12) |
| First running product service (SPEC) | any | Deployment environments, uptime monitoring | SPEC's ADR set |
| CI minutes/cost (CFO pack) | > free tier ×2 | CI optimization or self-hosted runner | ADR |

Reviewed quarterly by the CTO against the CFO's cost pack and the COO's ops report —
the growth plan is a standing agenda item, not a document that ages.

## 18. Revisions and Consistency

- **REV-10 — Framework/instance separation lands at the repository boundary.** One
  framework repo + per-project instance repos pinning a framework version; instance state
  and artifacts live in the instance repo. *Touches:* ARF-03 (this is its design
  resolution; implementation ticket remains), orchestrator state location (`CONTENTOS_PROJECT_ROOT`),
  artifact paths in future phase manifests.
- **Consistency confirmations:** Event log durability designed first (§7, §15, §16) per
  the engine's system-of-record stance. Knowledge tiers each have an infrastructure home
  (§4, §7, §10). CI table maps 1:1 to documented quality gates (ARF-02 closed by design;
  no gate left checkless). Worker Contract untouched — infrastructure carries engagements,
  it does not alter them. Foundation absorbed by reference (§4, §5, §6, §12) — zero
  re-legislation.

## 19. Open Questions

1. **OQ-17:** Commit engine events to the instance repo (auditable, but noisy history) or
   gitignore + archive-only (clean history, weaker hot durability)? → the OQ-11 storage
   ADR decides both, at Implement.
2. **OQ-18:** GitHub mobile notifications as the critical-alert channel — sufficient for
   a solo founder's response SLAs, or is a second channel (email rule) needed? → test
   during the first month of operation; CDR if it fails.
3. **OQ-19:** Framework-version pinning mechanics for instances (submodule, subtree, or
   copy-with-manifest)? → ADR at Implement with REV-10's ticket.

---

### Sign-off
- **Designer:** Chief Software Architect (CTO) · 2026-07-11
- **Approved by:** Stakeholder (Liliana) · 2026-07-11

> On approval, the designed-now components become the Implement rung's first
> infrastructure SPECs (ARF-02 leading), and §17 becomes the standing growth plan.
