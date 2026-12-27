# rfcs

Lightweight, pragmatic RFCs for human–AI software engineering workflows and conventions — published by **[ricebean.net](https://ricebean.net)** for open discussion and adoption.

This repository focuses on conventions that are:

- **Minimal by design** — easy to adopt on Day 1 and easier to extend later than to shrink.
- **Git-native & tool-optional** — plain Markdown, version control, and zero mandatory Day-1 tooling.
- **Domain-agnostic** — reusable across teams, languages, and agent ecosystems without vendor lock-in.

## RFC Index

| ID | Title | Status | Created |
| --- | --- | --- | --- |
| `0001` | [Human-AI Markdown Interfaces (`*.io.md`)](rfcs/0001-human-ai-markdown-interfaces.md) | `Draft` | 2026-12-27 |

**Lifecycle:** `Draft` (active iteration & real-world validation) → `Accepted` (stable convention) → `Superseded` (replaced by a newer RFC).

## At a Glance — RFC-0001 (`*.io.md`)

RFC-0001 defines human-owned Markdown files with a minimal 2-key YAML frontmatter header (`purpose`, `rules`) and designated fenced output blocks so AI agents know exactly *what* to prepare and *where* they may write:

````markdown
---
purpose: >
  Prepare release summary copy for human review and publishing.
rules:
  - Ground all claims in CHANGELOG.md and README.md.
  - Only edit designated output code blocks.
---

## Social Teaser

- **format:** `plain-single-paragraph` | **max_chars:** `280` | **exclude:** `beta`

```text
v2.4.0 is out with streaming CSV exports and configurable retry backoff.
```
````

### Quick Start

1. Copy the rule block from [`snippets/AGENTS.md`](snippets/AGENTS.md) into your repository's `AGENTS.md`.
2. Browse the standalone worked examples in [`examples/0001/`](examples/0001/):
   - [`RELEASE_BRIEF.io.md`](examples/0001/RELEASE_BRIEF.io.md) — constrained publishing brief
   - [`SYSTEM_FACTS.io.md`](examples/0001/SYSTEM_FACTS.io.md) — cross-repo AI-to-AI factsheet export
   - [`DESIGN_REVIEW.io.md`](examples/0001/DESIGN_REVIEW.io.md) — iterative human–AI review collaboration
3. Read the full draft specification in [`rfcs/0001-human-ai-markdown-interfaces.md`](rfcs/0001-human-ai-markdown-interfaces.md).

## Repository Structure

```text
rfcs/
├── rfcs/
│   ├── 0000-template.md                       # Minimal starter template for new RFCs
│   └── 0001-human-ai-markdown-interfaces.md   # RFC-0001: Human-AI Markdown Interfaces (*.io.md)
├── examples/
│   └── 0001/                                  # Standalone *.io.md examples from RFC-0001
├── snippets/
│   └── AGENTS.md                              # Copy-paste rule block for consuming repositories
├── scripts/
│   └── validate.py                            # Zero-dependency repository validator (Python 3 stdlib)
├── AGENTS.md                                  # Editorial & verification rules for AI agents
├── CONTRIBUTING.md                            # RFC lifecycle & public-mirror hygiene
├── LICENSE                                    # Dual license (CC-BY-4.0 prose + MIT code/examples)
└── README.md                                  # This overview and RFC status index
```

## Discussion & Feedback

Feedback on `Draft` RFCs — especially real-world usage reports, edge cases, and open questions — is welcome via **GitHub Discussions**, **Issues**, and **Pull Requests**.

To propose a new RFC or edit an existing one, read [`CONTRIBUTING.md`](CONTRIBUTING.md) and start from [`rfcs/0000-template.md`](rfcs/0000-template.md).

## Validation

Run the optional zero-dependency validator (Python 3 standard library only):

```bash
python3 scripts/validate.py
```

It checks:

- Balanced and properly nested Markdown code fences across all `*.md` files.
- RFC-0001 frontmatter and inline constraints on `examples/**/*.io.md`.
- Relative link resolution across documentation files.
- `README.md` RFC index synchronization with `rfcs/*.md`.
- Public-mirror hygiene (no internal URLs or local paths).

## License & Maintainer

Maintained by **[ricebean.net](https://ricebean.net)** (`ricebean.net software UG (haftungsbeschränkt)`).

Dual-licensed under [`LICENSE`](LICENSE):

- **Specification prose** (`rfcs/`, `README.md`, `CONTRIBUTING.md`, `AGENTS.md`): **CC-BY-4.0**
- **Examples, snippets, and scripts** (`examples/`, `snippets/`, `scripts/`): **MIT**
