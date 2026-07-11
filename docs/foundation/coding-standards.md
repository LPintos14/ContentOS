# Coding Standards

> Foundation #14. How we write code. Applies from the **Implement** rung onward. Until
> then it is the contract every future contributor (human or AI) agrees to.

## Philosophy

1. **Code is read far more than written.** Optimize for the next reader.
2. **Boring and clear beats clever and terse.**
3. **Consistency beats personal preference.** Match the surrounding code.
4. **Simple first.** Add complexity only when a documented need forces it.

## Language-agnostic rules

- **Small units.** Functions do one thing; files hold one cohesive concern.
- **Explicit over implicit.** No hidden side effects, no magic globals.
- **Fail loudly.** Validate inputs at boundaries; never swallow errors silently.
- **No dead code.** Delete it — git remembers.
- **No secrets in code.** Ever. See [configuration-strategy.md](configuration-strategy.md).
- **Comments explain *why*, not *what*.** The code says what; the comment says why.
- **Names follow** [naming-conventions.md](naming-conventions.md).

## Formatting & linting

- Every language uses an **auto-formatter** and a **linter**, configured in the repo.
- Formatting is **not** a matter of taste or review debate — the formatter decides.
- Lint and format run in CI and in a pre-commit hook; violations block merge.

## Errors & logging

- Use structured errors with actionable messages.
- Log at appropriate levels; never log secrets or personal data.
- Every externally-visible failure has a clear, non-leaky message.

## Dependencies

- Add a dependency only when it clearly beats writing it ourselves.
- New runtime dependencies with meaningful footprint require an
  [ADR](../decisions/adr/).
- Pin versions; keep them current; audit for vulnerabilities in CI.

## Tests

- Code ships with tests. Coverage targets live in [quality-standards.md](quality-standards.md).
- Tests are code: they follow these same standards.

## Per-language addenda

Language-specific rules (idioms, framework conventions) live in a
`docs/foundation/coding-standards.<lang>.md` addendum, created with the first code in
that language via an ADR. This document remains the language-agnostic baseline.
