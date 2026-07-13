# ADR-0005: Instance pinning by declared version

| Field | Value |
|-------|-------|
| **Status** | Accepted |
| **Date** | 2026-07-13 |
| **Deciders** | CTO; Stakeholder (via approved roadmap M3) |
| **Owner** | CTO |
| **Supersedes** | — |
| **Related** | [SPEC-0003](../../../specs/SPEC-0003-instance-separation.md), REV-10, ARF-03, OQ-19, [Infrastructure Design](../../../artifacts/infrastructure-design-2026-07-11.md) §12 |

## Context

REV-10 separates framework and instances at the repository boundary; OQ-19 left the
pinning mechanics open: how does an instance record — and control — which framework
version it runs against? Candidates: git submodule, git subtree, or a declared pin
checked at runtime.

## Decision

**Declared pin with runtime check.** Each instance's `contentos.json` records the
framework commit it was created against (`framework_pin`). The CLI compares the pin to
the running framework's commit on every `status` and **warns on mismatch — never
blocks**. Upgrading an instance = editing the pin in a reviewed instance commit
(the "pin bump PR" the roadmap describes), after which the warning clears.

The framework repo itself is instance #0 with pin `self` (always current by definition).

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| **A. Declared pin + runtime warning (chosen)** | Zero coupling of git machinery; instance repos stay tiny; upgrade is one reviewed line; works with any checkout layout | Compatibility is advisory, not enforced — acceptable while phases are consumed read-only |
| B. Git submodule | Hard version lock | Submodule UX tax on every clone/pull; couples instance history to framework refs; overkill for read-only consumption |
| C. Git subtree / full copy | Instance fully self-contained offline | Framework duplicated per instance; upgrades become merges — the drift machine ARF-06 exists to prevent |

## Consequences

- **Positive:** instances are near-empty repos (manifest + their own data); N instances
  share one framework checkout; the upgrade act is explicit, reviewed, and auditable in
  the instance's history.
- **Trade-offs:** a mismatched instance still runs (warning only). Escalation path: if a
  future framework change breaks manifest compatibility, the schema version
  (`phase.schema.json`, MAJOR rule from ER-03) is the enforcement point — not the pin.
- **Follow-ups:** enforcement upgrade (warn → block on MAJOR schema mismatch) joins the
  first framework MAJOR release; multi-machine instances inherit whatever checkout their
  runner uses — revisit with the cross-machine trigger (Infrastructure §17).

## Compliance

`status` surfaces the pin on every run (observable); the M3 test suite includes the
mismatch-warning test; OQ-19 is closed.
