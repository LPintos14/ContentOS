# LRN-0001: Fixture manifests must be distinct per phase

| Field | Value |
|-------|-------|
| **Type** | learning |
| **Date** | 2026-07-11 |
| **Status** | Active |
| **Sources** | PR #2 (M2), migration-test failure during development; tests/test_events.py CliEventTests fixture |
| **Tags** | testing, fixtures |

**Learning:** A test fixture that reuses one phase manifest for two pipeline entries
produces misleading assertions — the state was correct (`current: two`) but `status`
displayed the shared manifest's name/number, and the test appeared to catch a code bug
that did not exist.

**Why:** Debugging cost during M2 went to the wrong layer (reducer/CLI) when the defect
was the fixture's ambiguity. Fixtures are specs of expected behavior; ambiguous fixtures
specify ambiguously.

**How to apply:** Every fixture phase gets its own manifest directory with distinct
name/number. When a test asserts display output, the fixture must make each entity
visually distinguishable.
