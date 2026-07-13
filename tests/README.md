# tests

**Purpose:** the framework's automated test suite (SPEC-0001 / M1). Stdlib `unittest`;
no dependencies.

| File | Covers |
|------|--------|
| `test_gates.py` | Orchestrator gate logic (unit): criteria, self-review inheritance, approval |
| `test_pipeline_e2e.py` | End-to-end fixture pipeline: blocked gate → checks → approve → advance |
| `test_checks.py` | The check battery catches seeded defects (broken link, bad manifest, drift, secret) and passes on the real repo |
| `test_events.py` | Event sourcing (SPEC-0002): store roundtrip, reducer, golden replay (snapshot disposable), evidence enforcement, one-time legacy migration |

Run:

```bash
python3 -m unittest discover -s tests -v
```

Fixtures are generated in temp directories at runtime — nothing on disk to maintain.
