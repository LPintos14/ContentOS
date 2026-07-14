# LRN-0002: Legacy fallbacks must be instance-scoped

| Field | Value |
|-------|-------|
| **Type** | learning |
| **Date** | 2026-07-13 |
| **Status** | Active |
| **Sources** | PR #3 (M3), isolation test failure test_two_instances_are_isolated; fix in orchestrator/contentos.py migrate_if_needed |
| **Tags** | isolation, migration, instances |

**Learning:** A backward-compatibility fallback (importing the pre-M2 legacy snapshot)
applied to *any* instance leaked the framework's state into freshly created instances —
a new project was born with ten phases of someone else's history.

**Why:** Compatibility shims default to global scope unless explicitly bounded; in a
multi-tenant design (REV-10), any unscoped fallback is a cross-tenant leak waiting for
its first victim. The AC-2 isolation test caught it before merge.

**How to apply:** Every legacy/compat path must state which scope it serves (here:
instance #0 only) and be tested from a *different* scope. Isolation acceptance criteria
belong in every multi-tenant-adjacent SPEC.
