# Phase 2 — Organization Design Guide

The six layers, what belongs in each, and the discipline for specifying roles.

---

## The six layers

| Layer | Question it answers | Typical contents |
|-------|--------------------|------------------|
| **Executive** | Where are we going, and who is accountable? | Vision, strategy, final authority, external commitments |
| **Management** | Is the work flowing, and is it good? | Planning, prioritization, quality gates, coordination |
| **Worker** | Who produces the actual value? | Specialist producer roles (build, write, analyze, review) |
| **Infrastructure** | What does everything run on? | Platforms, environments, deployments, reliability, security operations |
| **Knowledge** | What do we know, and can we find it? | Handbook curation, decision log, artifacts, institutional memory |
| **Automation** | What runs without a human? | Pipelines, gates, schedulers, monitors, retry/recovery machinery |

Layers are **responsibilities, not headcount**: one person or one agent may hold roles in
several layers at first. The design names roles; staffing maps to them later.

## The nine attributes — how to write each

1. **Mission** — one sentence; why the role exists. If it needs two, it's two roles.
2. **Responsibilities** — the recurring duties. Verbs, not aspirations.
3. **Authority** — what the role may do *without asking* (spend, approve, block, deploy).
4. **Inputs** — what it consumes, and from whom (artifacts, signals, requests).
5. **Outputs** — what it produces, for whom, in what form.
6. **KPIs** — how we measure the role is working. Numeric where possible.
7. **Communication** — with whom it talks, in which channel/cadence.
8. **Decision rights** — which decision types this role *owns* (one owner per type).
9. **Escalation rules** — what it must escalate, to whom, and when (triggers, not vibes).

## Design rules

- **Single-responsibility applies to roles** as much as to components.
- **Every output has a consumer.** An output nobody consumes is deleted work.
- **Every KPI has an owner and a source.** Unmeasurable KPIs are not KPIs.
- **Escalations form a DAG** ending at the Executive layer — no cycles, no dead ends.
- **AI roles get the same nine attributes.** An agent without defined authority and
  escalation rules is a liability, not staff.
- **Mark each role** `[Human]`, `[AI]`, or `[Hybrid]`, with the intended trajectory
  (e.g. Hybrid → AI as trust accrues under the Autonomize rung).

## Wiring checks (before the Self-Review)

- Trace one piece of work end-to-end through the layers: intake → decision → production
  → quality → delivery → learning. Every hop must land on a defined role.
- For each decision type in the design, confirm exactly one role holds the right.
- Confirm no role's escalation terminates in a role without authority to resolve it.
