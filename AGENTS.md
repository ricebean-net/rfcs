# AGENTS.md

Instructions for AI agents working in the `rfcs` repository.

## Repository Structure

- `rfcs/` — Specification documents (`0000-template.md`, `0001-human-ai-markdown-interfaces.md`, ...). Use 4-digit zero-padded, lowercase kebab-case filenames.
- `examples/<rfc-id>/` — Standalone, runnable example files corresponding to each RFC (e.g., `examples/0001/*.io.md`).
- `snippets/` — Copy-paste snippets intended for consuming repositories (e.g., `snippets/AGENTS.md`).
- `scripts/validate.py` — Zero-dependency validator (Python 3 stdlib only).
- `README.md` — Repository overview and RFC status index table (`ID | Title | Status | Created`).
- `CONTRIBUTING.md` — RFC lifecycle (`Draft` → `Accepted` → `Superseded`) and review process.

## Core Rules

1. **No internal artifacts.** This repository is designed to be mirrored publicly to GitHub. **MUST NOT** introduce internal URLs, ticket IDs, private repository names, or company-specific identifiers in documents, examples, or commit messages. Use generic examples.
2. **Normative language.** All RFCs use BCP 14 keywords (`MUST`, `MUST NOT`, `REQUIRED`, `SHALL`, `SHALL NOT`, `SHOULD`, `SHOULD NOT`, `RECOMMENDED`, `MAY`, `OPTIONAL`) as defined in RFC 2119 and RFC 8174 when written in all capitals.
3. **Keep RFCs minimal and focused.** Avoid boilerplate, marketing language, and scope creep. Start new RFCs by copying `rfcs/0000-template.md`.
4. **Keep index and snippets in sync.**
   - When adding a new RFC or changing its `Status`, update the status table in `README.md`.
   - When updating normative rules or examples inside an RFC, update the corresponding files in `examples/<rfc-id>/` and `snippets/` if affected.

## Working with `*.io.md` Files (RFC-0001)

- Any `*.io.md` file is a human-owned interface contract governed by `rfcs/0001-human-ai-markdown-interfaces.md`.
- **MUST** read and evaluate the YAML frontmatter header (`purpose`, `rules`) before processing or editing the file.
- **MUST** follow all `rules` and section-level constraints strictly. Only modify designated writable output fences; treat everything outside them (and any reference/read-only fences) as read-only unless explicitly instructed otherwise by the developer.
- When tools/shell execution are available, **SHOULD** verify deterministic constraints (`max_chars`, `min_chars`, line breaks, `exclude`, valid JSON/YAML, balanced code fences) programmatically rather than by estimation.

## Verification Before Finishing

- Ensure all Markdown code fences are balanced and properly nested (use 4-backtick fences when wrapping content that contains 3-backtick blocks).
- Ensure all relative links between `README.md`, `rfcs/`, `examples/`, and `snippets/` resolve cleanly.
- Keep diffs strictly scoped to the requested task; do not reformat unrelated sections or files.
- Run `python3 scripts/validate.py` and ensure it exits cleanly.
