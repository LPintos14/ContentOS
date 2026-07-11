# Phase 7 — Infrastructure Design Guide

The 15 components, the boring-first stance, and the trigger discipline.

---

## The stance: boring, with measured triggers

Infrastructure earns complexity only from evidence. Each of the 15 components lands in
one of two buckets:

- **Designed-now:** the workload exists today; specify the concrete design.
- **Deferred-with-trigger:** the workload does not exist yet; specify the *numeric*
  threshold that activates it and the ADR that decides it. The trigger must be observable
  in the company's own metrics (engine events, CI stats, repo size, cost reports).

A third bucket — "someday/maybe" — does not exist in this design.

## The 15 components — what each must answer

1. **Repositories** — how many, what boundaries (framework vs. project instances,
   ARF-03), hosting, access model.
2. **Folder structure** — by reference to `repository-structure.md`; add only what the
   approved designs introduced (learnings register, logs, archives).
3. **Configuration** — by reference to `configuration-strategy.md`; name what varies per
   environment *today*.
4. **Secrets** — where they live now, rotation per policy, and the trigger for a managed
   secrets service.
5. **Logging** — formats, locations, and retention for each log class (engine events,
   engagement logs, CI logs), consistent with the knowledge tiers.
6. **Databases** — what plays the database role today, its honest limits, and the
   triggers for a real one.
7. **Queues** — what plays the queue role today (the engine's scheduler state), and the
   trigger for real queue infrastructure.
8. **Storage** — hot (working) vs. cold (archive) storage; where each lives; cost posture.
9. **CI/CD** — the checks that run on every change (this is ARF-02's enforcement design),
   the pipeline stages, and what blocks merge.
10. **Deployment** — what "deploy" means for the framework today (releases/tags) and the
    design that activates when a running product exists.
11. **Monitoring** — how Watchdog signals become visible to a solo founder (channels,
    digest vs. page), uptime posture for the pieces that run.
12. **Testing** — the test pyramid for the framework itself: what layers exist, where
    they run, coverage per the quality standards.
13. **Backup** — what is backed up, where, how often, and the restore verification cadence.
14. **Disaster Recovery** — scenarios, RPO/RTO per scenario, the runbook outline, and the
    DR test cadence. Recovery must lean on designed properties (git distribution, event
    replay), not heroics.
15. **Scalability strategy** — the consolidated trigger table: metric → threshold →
    activated component → decision vehicle. This section *is* the growth plan.

## Disciplines

- **One provider until it hurts** (ASM-3). Multi-provider is an availability strategy for
  companies that have availability problems; today it is just two bills.
- **Git-native until evidence.** Files in git are versioned, backed up, distributed, and
  auditable for free — the bar for leaving git is a workload git demonstrably fails.
- **The event log is the load-bearing data.** Its durability gets designed first
  (OQ-11 resolution path); everything else derives or regenerates.
- **RPO/RTO are promises.** State them in minutes/hours, test them on a cadence, and log
  the test results as events like everything else.
- **CI is the gate's muscle.** Every documented quality gate (quality-standards.md) maps
  to a named CI check — a gate without a check is a documented wish (ARF-02).
