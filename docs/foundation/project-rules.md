# Project Rules

> Foundation #9. The short, non-negotiable constitution of ContentOS. Everything else in
> the handbook elaborates these. When in doubt, obey a rule here.

## The rules

1. **Follow the methodology.** Never skip a rung of the
   [ladder](../../METHODOLOGY.md). Think before designing; design before documenting;
   document before implementing; and so on.

2. **Document before you build.** No implementation without an approved
   [SPEC](../templates/spec-template.md). No architectural choice without an
   [ADR](../decisions/adr/). No company choice without a [CDR](../decisions/cdr/).

3. **Never assume — ask or record.** Missing information becomes a question or an Open
   Question, never a silent guess.

4. **`main` is always releasable.** Every change is reviewed, green, and traceable before
   it merges. See [quality-standards.md](quality-standards.md).

5. **Nothing merges unreviewed.** No self-approval. See
   [review-process.md](review-process.md).

6. **Decisions are permanent.** ADRs and CDRs are append-only: superseded, never edited
   away. The reasoning is preserved for those who come later.

7. **No secrets in the repository.** Not once, not "temporarily." See
   [configuration-strategy.md](configuration-strategy.md).

8. **One source of truth.** Every fact, setting, and decision has exactly one authoritative
   home. Duplicated knowledge is a bug.

9. **Consistency over preference.** Match the established conventions; change them by
   changing the handbook, not by deviating.

10. **The handbook governs.** If a rule is not written down here, it is not a rule; if a
    practice contradicts the handbook, the handbook wins until amended.

## Amending the rules

These rules change only through a reviewed change to this document, and — because they are
foundational — an accompanying [ADR](../decisions/adr/) or [CDR](../decisions/cdr/)
recording why.

## Precedence

Legal/compliance > these rules > foundation documents > templates > convention. (Mirrors
the [handbook precedence](../README.md#precedence).)
