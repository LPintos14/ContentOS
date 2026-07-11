# Documentation Standards

> Foundation #15. *How* to write documentation well. (For *what* docs exist and *why*, see
> [documentation-strategy.md](documentation-strategy.md).)

## Format

- **Markdown**, GitHub-flavored.
- **One sentence per line is encouraged** for clean diffs on prose-heavy docs.
- Wrap at a sensible width; do not reflow entire paragraphs in unrelated edits.
- ASCII only in structure; prose may use accented characters where correct.

## Voice & style

- **Direct and active.** "Run the migration," not "the migration should be run."
- **Second person** for instructions ("you"), **imperative** for steps.
- **Precise over friendly.** Define terms once; use them consistently.
- **Short.** If a section can be a table or a list, make it one.
- Write for a competent newcomer, not for yourself six months ago.

## Structure

- Every document opens with a one-line **purpose** blockquote.
- Use descriptive headings; a reader should navigate by headings alone.
- Prefer tables for comparisons, lists for steps, prose for reasoning.
- Link generously to related docs using **repo-relative** paths.

## Accuracy is the prime directive

- Documentation that disagrees with reality is a **bug**, filed and fixed like one.
- Update docs **in the same change** as the behavior they describe.
- When unsure, write what is true and mark unknowns explicitly — never guess in prose.

## Ownership & front matter

- State the **owner** (a role) at the top of foundation and strategy docs.
- Templates, decisions, and specs carry the metadata their template defines.

## Diagrams

- Prefer text-first: ASCII diagrams and Mermaid, which version and diff cleanly.
- Binary images are a last resort; when used, keep the source alongside them.

## Definition of done for a document

- [ ] Opens with a purpose line.
- [ ] Accurate as of this commit.
- [ ] Linked from its index (e.g. the [handbook](../README.md)).
- [ ] Passes the [review process](review-process.md) like any change.
