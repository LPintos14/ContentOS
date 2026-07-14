# Disaster Recovery Runbook

> The Infrastructure Design §16 made operational (SPEC-0008 / M8). RPO ≤ one push;
> RTO ≤ 1 h for machine loss. Recovery leans on designed properties — git distribution
> and event replay — never heroics.

## The flow

**Detect → declare (a `drill`/incident event) → restore per scenario → verify →
post-mortem to the learnings register.**

## Scenarios

| Scenario | Do this |
|----------|---------|
| **Machine loss** | New machine → install `gh` → `gh auth login` → `git clone https://github.com/LPintos14/ContentOS` → `python3 orchestrator/contentos.py status` (state replays from the committed event log) → re-clone instance repos the same way. Verify: battery green, status shows the expected phase. *(RTO ≤ 1 h, RPO ≤ last push.)* |
| **GitHub outage (transient)** | Keep working locally; push when it returns. Git is distributed — nothing to do. |
| **GitHub account/provider loss** | Restore from the newest bundle: `git clone contentos-<date>.bundle contentos` → choose a new host → ADR for the platform change. *(RPO ≤ 1 month — the bundle cadence.)* |
| **Event-log corruption** | Security-grade incident (engine §7): the log wins over snapshots, git history wins over a corrupted working copy — `git checkout` the last good `logs/events/*.jsonl`, replay, verify with the battery. Manual `correction` events only with CEO authorization. |
| **Secrets compromise** | Rotate both classes now (GitHub token: `gh auth refresh`; model keys: provider console) → audit recent events/commits → post-mortem. *(Hours, not days.)* |

## Backups

```bash
python3 scripts/backup_mirror.py            # monthly: dated bundle + AUTOMATIC restore drill
```

The script clones its own bundle and compares HEAD — **the verification is the drill** —
and logs the result as a `drill` event. Keep one copy offline (external drive), per the
provider-loss hedge.

## Cadence (from the infrastructure design)

| Test | Cadence |
|------|---------|
| Bundle + restore verification | Monthly (scripted, automatic) |
| Mirror-restore check from the *offline* copy | Quarterly |
| Full machine-loss drill (clean environment) | Annually |

Every drill result is an event; a failed verification is a critical finding — fix the
backup before anything else, because at that moment you don't have one.
