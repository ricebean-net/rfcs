# AGENTS.md

Instructions for AI agents working in the `rfcs` repository.

## Repository Structure

- `rfcs/` — Specification documents (`0000-template.md`, `0001-human-ai-markdown-interfaces.md`, ...). Use 4-digit zero-padded, lowercase kebab-case filenames.
- `examples/<rfc-id>/` — Standalone, runnable example files corresponding to each RFC (e.g., `examples/0001/*.io.md`).
- `snippets/<rfc-id>/` — Copy-paste snippets intended for consuming repositories (e.g., `snippets/0001/AGENTS.md`).
- `scripts/validate.py` — Zero-dependency validator (Python 3 stdlib only).
- `README.md` — Repository overview and RFC status index table (`ID | Title | Status | Created`).
- `CONTRIBUTING.md` — RFC lifecycle (`Draft` → `Accepted` → `Superseded`) and review process.

## Core Rules

1. **No internal artifacts.** This repository is designed to be mirrored publicly to GitHub. **MUST NOT** introduce internal URLs, ticket IDs, private repository names, or company-specific identifiers in documents, examples, or commit messages. Use generic examples.
2. **Normative language.** All RFCs use BCP 14 keywords (`MUST`, `MUST NOT`, `REQUIRED`, `SHALL`, `SHALL NOT`, `SHOULD`, `SHOULD NOT`, `RECOMMENDED`, `MAY`, `OPTIONAL`) as defined in RFC 2119 and RFC 8174 when written in all capitals.
3. **Keep RFCs minimal and focused.** Avoid boilerplate, marketing language, and scope creep. Start new RFCs by copying `rfcs/0000-template.md`.
4. **Keep index and snippets in sync.**
   - When adding a new RFC or changing its `Status`, update the status table in `README.md`.
   - When updating normative rules or examples inside an RFC, update the corresponding files in `examples/<rfc-id>/` and `snippets/<rfc-id>/` if affected.

## Working with `*.io.md` Files (RFC-0001)

- **MUST** read and follow `rfcs/0001-human-ai-markdown-interfaces.md` before processing or editing any `*.io.md` file; if a requirement is ambiguous, ask the developer before editing.

## Verification Before Finishing

- Ensure all Markdown code fences are balanced and properly nested (use 4-backtick fences when wrapping content that contains 3-backtick blocks).
- Ensure all relative links between `README.md`, `rfcs/`, `examples/`, and `snippets/` resolve cleanly.
- Keep diffs strictly scoped to the requested task; do not reformat unrelated sections or files.
- Run `python3 scripts/validate.py` and ensure it exits cleanly.
