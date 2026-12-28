# Contributing

This repository tracks lightweight, pragmatic RFCs for human–AI workflows and conventions. Keep proposals concise, focused on real problems, and free of internal/company-specific artifacts.

## RFC Lifecycle

| Status | Meaning |
| --- | --- |
| `Draft` | Initial proposal under active iteration and real-world validation. |
| `Accepted` | Validated in practice and adopted as a stable convention. |
| `Superseded` | Replaced by a newer RFC (link the replacement in the header or abstract). |

## How to Propose a New RFC

1. **Copy the template:** Create `rfcs/<NNNN>-<short-kebab-title>.md` from `rfcs/0000-template.md`, using the next available 4-digit zero-padded number.
2. **Use normative language:** Write binding requirements with BCP 14 keywords (`MUST`, `MUST NOT`, `REQUIRED`, `SHALL`, `SHALL NOT`, `SHOULD`, `SHOULD NOT`, `RECOMMENDED`, `MAY`, `OPTIONAL`) per RFC 2119 and RFC 8174.
3. **Add snippets and examples (if applicable):** Place copy-paste snippets for consuming repositories under `snippets/<NNNN>/`, and optional full-length anonymized reference files under `examples/<NNNN>/`.
4. **Update the index:** Add the new RFC as `Draft` in the status table in `README.md`.
5. **Open a Merge/Pull Request:** Summarize the problem being solved, key design trade-offs, and any open questions.

## Updating Existing RFCs

- Keep changes scoped to the RFC being modified and update `snippets/<NNNN>/` and `examples/<NNNN>/` when normative rules change.
- Update the `Status` field in both the RFC header table and `README.md` when promoting a `Draft` to `Accepted` or marking an RFC as `Superseded`.
- Avoid breaking changes to `Accepted` RFCs; prefer a new RFC that supersedes the previous one.

## Public-Mirror Hygiene

This repository is designed to be mirrored publicly. **MUST NOT** include internal URLs, ticket IDs, private repository names, credentials, or company-specific identifiers in documents, examples, or commit messages. Use generic examples instead.
