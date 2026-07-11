# README Structure

> Foundation #10. The required shape of a `README.md`. The **root** README uses all
> sections; a **folder** README may use just Purpose, Contents, and Conventions. Copy the
> skeleton below and fill it in.

## Required sections (root README)

1. **Title & one-liner** — the project name and a single sentence on what it is.
2. **Overview** — 2–4 sentences: the problem, who it's for, the approach.
3. **Status & version** — current version and maturity (badge or line).
4. **Quick start** — the shortest path to running or using it.
5. **Structure** — the top-level layout, linking [repository-structure.md](../foundation/repository-structure.md).
6. **Documentation** — link to the [Engineering Handbook](../README.md).
7. **Contributing** — link to [CONTRIBUTING.md](../../CONTRIBUTING.md).
8. **Versioning & changelog** — link the strategy and [CHANGELOG.md](../../CHANGELOG.md).
9. **License** — the license and a link.

## Rules

- The README is the **front door**: accurate, current, and skimmable in under a minute.
- It **links** to detail; it does not duplicate it. One source of truth.
- Keep it updated in the same change as the behavior it describes.

## Skeleton

```markdown
# <Project Name>

<One-sentence description.>

## Overview
<2–4 sentences.>

## Status
Version <x.y.z> · <maturity>

## Quick start
<Minimal steps to run/use.>

## Structure
<Top-level layout; link to repository-structure.md.>

## Documentation
See the Engineering Handbook in `docs/`.

## Contributing
See CONTRIBUTING.md.

## Versioning & Changelog
SemVer. See CHANGELOG.md.

## License
<License> — see LICENSE.
```

## Folder README skeleton

```markdown
# <folder name>

**Purpose:** <one sentence.>

## Contents
<what lives here.>

## Conventions
<rules specific to this folder, or "See docs/foundation/.">
```
