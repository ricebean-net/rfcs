## Human-AI Interface Files (`*.io.md`)

- Treat every `*.io.md` file as a human-owned interface contract governed by RFC-0001.
- **MUST** read the YAML frontmatter (`purpose`, `rules`) before processing or editing the file.
- **MUST** edit only designated output fenced blocks (empty placeholders, fences following inline constraint lines, or sections marked writable in `rules`); never modify frontmatter, surrounding structure, or `readonly`/`example` reference fences unless explicitly instructed by the developer.
- When shell/script tools are available, **SHOULD** verify deterministic constraints (`max_chars`, `min_chars`, line breaks, `exclude`, JSON/YAML validity, balanced fences) programmatically rather than estimating.
