# Configuration Strategy

> Foundation #19. How the system is configured across environments — safely.

## Principles

1. **Config is separate from code** (twelve-factor). The same build runs everywhere;
   only configuration differs.
2. **Secrets are never committed.** Not in code, not in config files, not in history.
3. **Every setting has a documented default** and a single source of truth.
4. **Fail fast on misconfiguration.** Validate config at startup; refuse to run if invalid.

## Layers, in order of precedence

```
1. Runtime environment variables        (highest — overrides everything)
2. Environment config files             (config/<env>.*, non-secret)
3. Committed defaults                    (config/default.*)   (lowest)
```

Later layers override earlier defaults. Secrets only ever enter via layer 1 or a secrets
manager — never layers 2–3.

## Where things live

| Kind | Location | Committed? |
|------|----------|-----------|
| Non-secret defaults | `config/default.*` | Yes |
| Per-environment non-secret | `config/<env>.*` | Yes |
| Secrets | Secrets manager / env vars | **Never** |
| Example/template | `config/.env.example` | Yes (values blanked) |
| Local developer overrides | `.env.local` | **No** (git-ignored) |

## Environment variables

- Namespaced and `UPPER_SNAKE_CASE`: `CONTENTOS_<AREA>_<NAME>`.
- Documented in `config/.env.example` with a description and whether it is required.
- Typed and validated at startup; a missing required var stops the boot with a clear error.

## Secrets

- Stored in a dedicated secrets manager; injected at runtime.
- Rotated on a schedule and on any suspected exposure.
- A committed secret is a security incident: rotate immediately, then scrub — assume it
  is compromised the moment it lands in history.
- Secret scanning runs in CI and pre-commit ([quality-standards.md](quality-standards.md)).

## Changing configuration

- New settings ship with their default, documentation, and validation in the same change.
- Environment-shaping decisions (new environment, new secret store) are
  [ADRs](../decisions/adr/).
