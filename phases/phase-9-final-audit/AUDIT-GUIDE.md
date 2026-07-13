# Phase 9 — Audit Guide

The 11 areas, the finding taxonomy, and the verdict rules.

---

## Method: evidence first

For each area, gather evidence **before** judging: run the mechanical checks, open the
governing documents, trace at least one real chain end-to-end. The audit's questions per
area:

| # | Area | The audit asks |
|---|------|---------------|
| 1 | Architecture | Do the approved designs cohere? Are the REV chains intact? Where does reality diverge from design, and is the divergence tracked? |
| 2 | Documentation | Is every document accurate *as of this commit*? Any stale scopes, orphan references, index gaps? (Defects found here are fixed now.) |
| 3 | Agents | Are all agent roles specified to the depth the designs require? Are the gaps (unwritten prompts, missing specs) tracked? |
| 4 | Management | Do decision rights, escalations, and SLAs hold together? Is anything decided nowhere or in two places? |
| 5 | Knowledge | Are the tiers real (homes exist or tracked)? Do sample decision↔artifact↔event chains resolve? Is the index current? |
| 6 | Infrastructure | Does what runs match the approved design? Are RPO/RTO commitments credible *today*, not just at M-something? |
| 7 | Automation | What actually runs without a human right now? Is every manual step either designed-to-be-manual or a tracked gap? |
| 8 | Security | Secret scan clean? Access model as documented? Legal posture? Is the *current working practice* consistent with the documented one — and if not, is the exception recorded? |
| 9 | Maintainability | Could a new contributor (human or AI) inherit this from the docs alone? What only works because the builder remembers? |
| 10 | Scalability | Are the triggers live and observable? Any bottleneck already visible at today's scale? |
| 11 | Testing | What is verified by committed, repeatable checks vs. session ad-hoc? Is the gap tracked with a closing milestone? |

## Finding taxonomy

Each finding: `FA-NN`, area, one of the five hunt categories (weakness / bottleneck /
technical debt / missing documentation / security risk), evidence, and its **resolution
class**:

- **Fixed now** — documentation defects; corrected in this phase's change.
- **Tracked** — maps to an existing roadmap milestone/ticket (name it).
- **Accepted exception** — a deliberate, recorded deviation with owner and expiry
  (per the quality-standards escalation rule).
- **New ticket** — nothing covers it; it enters the roadmap's matrix (and the roadmap is
  updated — a plan that can't absorb audit findings is dead paper).

## Verdict rules

- **Pass** — no unresolved findings outside tracked/accepted classes.
- **Pass with conditions** — same, plus named conditions on the Implement rung's start
  (e.g. "must begin with M1").
- **Fail** — any finding with no resolution class; implementation stays blocked until
  re-audit.

The verdict names what implementation must do **first**, because the audit knows where
the floor is weakest.
