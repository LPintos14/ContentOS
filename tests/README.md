# tests

**Purpose:** the framework's automated test suite (SPEC-0001 / M1). Stdlib `unittest`;
no dependencies.

| File | Covers |
|------|--------|
| `test_gates.py` | Orchestrator gate logic (unit): criteria, self-review inheritance, approval |
| `test_pipeline_e2e.py` | End-to-end fixture pipeline: blocked gate → checks → approve → advance |
| `test_checks.py` | The check battery catches seeded defects (broken link, bad manifest, drift, secret) and passes on the real repo |
| `test_events.py` | Event sourcing (SPEC-0002): store roundtrip, reducer, golden replay (snapshot disposable), evidence enforcement, one-time legacy migration |
| `test_instances.py` | Instance separation (SPEC-0003): init, side-by-side isolation, pin-mismatch warning, instance #0 backward compatibility |
| `test_tasks.py` | Task engine v1 (SPEC-0004): golden walk, typed retries + escalation, approval timeout (never auto-approve), cycle rejection, dependency blocking, park/auto-resume, WIP limit, rework cap, invalid transitions |
| `test_evals.py` | Eval harness (SPEC-0005): real prompts pass Tier 1, degraded-prompt canary fails, reviewer refusal covered, version discipline, behavioral machinery via fake runner |
| `test_knowledge.py` | Knowledge v1 (SPEC-0006): unindexed artifact fails, unsourced learning fails, linkage audit catches seeded breaks + passes on the real repo, "has X been tried?" resolves |
| `test_watchdog.py` | Watchdog v1 (SPEC-0007): stall alert via channel command, dedup on re-scan, critical escalates once after 1h, ack stops escalation, stdout fallback, digest from real committed events |
| `test_backup.py` | Backup/DR drill (SPEC-0008): bundle created, restore verified by clone+HEAD compare, drill event logged |

Run:

```bash
python3 -m unittest discover -s tests -v
```

Fixtures are generated in temp directories at runtime — nothing on disk to maintain.
