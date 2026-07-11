# Phase 6 — Knowledge System Design Guide

The tier model, the 11 components, and the disciplines that keep knowledge trustworthy.

---

## Design order

Design the **tier model first**: every component then slots into a tier with one home,
one owner, and one lifecycle. Components designed before the tiers exist end up homeless
or duplicated.

## The tier model (design to this shape)

| Tier | Nature | Mutability | Examples |
|------|--------|------------|----------|
| **Canonical** | How we work; what we decided | Living (foundation) / append-only (decisions) | Handbook, ADR/CDR, methodology |
| **Operational** | What we are building and have built | Versioned, supersedable | SPECs, phase artifacts, prompts |
| **Episodic** | What happened | Append-only, high-volume | Event log, engagement logs, review findings |
| **Distilled** | What we learned | Curated, revisable | Learnings register, patterns, post-mortems |

Knowledge flows **downward in trust, upward in volume**: episodic events are distilled
into learnings; learnings harden into canonical standards via governed proposals — never
by silent edit.

## The 11 components — what each must answer

1. **Knowledge Base** — the complete taxonomy: every knowledge type → tier, home, owner,
   lifecycle. The inventory of what exists today is the starting point.
2. **Documentation** — how the docs-as-code foundation plugs into the tiers; what gaps
   remain (by reference to the strategy/standards, not re-legislation).
3. **Memory** — the tiers as agent memory: what a worker reads at start (working memory
   assembly) and writes at end (via the Curator); write-path rules.
4. **Decision Records** — ADR/CDR linkage discipline: decisions ↔ artifacts ↔ events;
   how a reader travels from "why" to "what" to "when".
5. **Versioning** — how each tier versions (by reference to the strategy); supersession
   chains; what "current of record" means mechanically.
6. **Templates** — the template registry: which exist, who owns them, how they evolve.
7. **Prompt Library** — prompts as production artifacts: registry, versioning,
   eval-gated changes, and who may alter which prompt class.
8. **Context Management** — the per-engagement context budget: assembly order
   (canonical → operational → episodic), relevance rules, freshness verification, and
   the hard bound. Anti-pattern to design against: "load everything just in case."
9. **Long-term memory** — retention per tier; distillation cadence; archival vs.
   deletion; what is kept forever (decisions, learnings) vs. compacted (episodic bulk).
10. **Search strategy** — how humans and agents find truth: index-first navigation,
    naming conventions as searchability, question-routing (which question type → which
    store), full-text as fallback, and the declared trigger for anything fancier.
11. **Learning strategy** — the closed loop: observe (episodic) → distill (Curator) →
    propose (governed changes to standards/prompts/briefs) → operate better. Cadences,
    owners, and how learning evidence feeds the autonomization trust gates.

## Disciplines

- **One home per fact; links everywhere else.** Duplication is the enemy; linking is free.
- **The Curator mediates writes to shared knowledge** — workers propose, the Curator
  places. Prevents taxonomy rot without bottlenecking reads (reads are open to all).
- **Freshness beats completeness in context.** A stale "fact" loaded confidently is worse
  than a gap the agent knows about.
- **Distillation cites its sources.** Every learning links the episodes that produced it,
  so it can be re-audited when it starts steering decisions.
- **Design search for the questions actually asked**: "what did we decide about X?",
  "what governs Y?", "has Z been tried?", "what is current of record for W?" — each gets
  a designed path, not a shrug toward grep.
