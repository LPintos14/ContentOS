# digests

**Purpose:** the Watchdog's weekly digests (SPEC-0007) — the COO's operational artifact,
generated from the instance's event streams. Non-critical findings live here (severity
budget); critical conditions alert immediately instead.

Generate: `python3 scripts/watchdog.py digest` · Read:
[monitoring runbook](../../docs/guides/monitoring-runbook.md). Files are dated
(`digest-YYYY-MM-DD.md`) and committed as operational history.
