# RFC-0001: Human-AI Markdown Interfaces (`*.io.md`)

| Field | Value |
| --- | --- |
| **RFC** | `0001` |
| **Title** | Human-AI Markdown Interfaces (`*.io.md`) |
| **Status** | Draft |
| **Author** | Dr. Stefan Meissner |
| **Created** | 2026-12-27 |
| **Discussion** | [GitHub Discussion #1](https://github.com/ricebean-net/rfcs/discussions/1) |

The key words **MUST**, **MUST NOT**, **REQUIRED**, **SHALL**, **SHALL NOT**, **SHOULD**, **SHOULD NOT**, **RECOMMENDED**, **MAY**, and **OPTIONAL** in this document are to be interpreted as described in BCP 14 (RFC 2119 and RFC 8174) when, and only when, they appear in all capitals.

---

## Abstract

`*.io.md` is a lightweight, pragmatic draft convention for **human-owned, AI-prepared data interfaces** using plain Markdown and Git, designed for immediate real-world validation with zero mandatory tooling. Every `*.io.md` file starts with a minimal Markdown header defining the file's **Purpose** and **Rules**. By default, **AI-prepared output lives strictly inside designated output fenced blocks (` ``` `)**, leaving surrounding human specification and human-authored reference code blocks read-only.

AI agents **MUST** read and follow the header before processing or modifying a `*.io.md` file, unless explicitly instructed otherwise by the developer. Contract and file evolution are tracked natively in **Git**.

---

## 1. Problem Statement

Software teams increasingly maintain Markdown files that are **not** ordinary free-form documentation, but structured **data-preparation interfaces** read or written by AI agents. Treating them as plain, unstructured Markdown fails in five recurring ways:

1. **Contracts live in ephemeral chat, not in the file.** Formatting expectations, length limits, exclusions, scope boundaries, and source-of-truth rules disappear when a conversation ends and must be re-explained to every new agent.
2. **Undefined edit boundaries.** Without a clear boundary between specification and output, AI agents routinely alter human-defined structure, instructions, identifiers, or reference links, forcing manual diff policing.
3. **Hard-to-extract AI output.** When AI output blends directly into surrounding prose, humans cannot copy-paste it cleanly and downstream agents cannot isolate the prepared payload reliably.
4. **No file-level distinction from regular documentation.** Neither humans nor agents can tell from a directory listing whether a `.md` file is general documentation or a binding interface contract.
5. **Uncheckable constraints.** Deterministic requirements (length bounds, single-line formatting, prohibited terms, valid structured syntax) are often verified only manually when output is pasted into or parsed by a downstream system.

---

## 2. Core Principles

1. **Human Ownership.** The human **always** owns the file, its structure, and its intent. The AI collaborates by preparing output strictly according to the human-defined contract.
2. **Minimal, Self-Describing Header.** Keep the header small (2 standard fields: **Purpose** and **Rules**) so every `*.io.md` file defines its intent, grounding references, and behavioral rules directly.
3. **Git-Native Evolution.** Interface files live in version control alongside the code they describe; commits, branches, tags, and `git diff` provide history, reviewability, and traceability.
4. **Mandatory Read-Header-First Gate.** AI agents **MUST NOT** process, transform, or modify a `*.io.md` file without first reading and evaluating its Markdown header.
5. **Binding Contract with Explicit Developer Override.** Header declarations are strictly binding on AI agents **unless explicitly instructed otherwise by the developer** in the current request. Any override applies strictly to what the developer requested and leaves all remaining rules intact.
6. **Designated Output Fences by Default.** Placing AI-prepared output only inside designated output fenced blocks (` ``` `) gives humans one-click copy-paste while keeping surrounding specification and human-authored reference code blocks read-only.

---

## 3. File Naming & Identification (`*.io.md`)

- **Extension:** Interface files **MUST** use the compound suffix `*.io.md` (for example: `RELEASE.io.md`, `ARCHITECTURE_EXPORT.io.md`, `PORTAL_COPY.io.md`).
  - Keeping `.md` as the final suffix preserves native Markdown rendering, linting, and editor support.
  - Using `.io.md` signals the **Input (human specification) / Output (AI-prepared data)** boundary at a glance.
- **Mandatory Header:** Every `*.io.md` file **MUST** begin on line 1 with a `> [!IMPORTANT]` Markdown callout block containing at minimum **Purpose:**.

---

## 4. Header Contract Schema

The header stays intentionally minimal — **2 standard fields**, zero boilerplate. Using a `> [!IMPORTANT]` Markdown callout (rather than YAML frontmatter) keeps multi-sentence descriptions and rule lists readable in repository previews, visually separates the contract from the body, supports inline code and links, and avoids YAML quoting edge cases.

### Reference Schema

```markdown
> [!IMPORTANT]
> **Purpose:** <What data this file prepares and who consumes it (human, agent, or both).>
>
> **Rules:**
> - <Grounding sources, file structure, read-only vs. writable overrides, scope, and quality rules>
```

### Field Definitions

| Field | Requirement | Format | Description |
| --- | --- | --- | --- |
| **Purpose:** | **MUST** | paragraph | What data this interface prepares, why it exists, and who consumes it (human, downstream agent, or both). |
| **Rules:** | **SHOULD** | bullet list | File-specific rules covering authoritative source references, scope limits, tone/quality requirements, and any explicit extensions or overrides to RFC-0001 defaults. Inline Markdown (code spans, links) **MAY** be used. |

Contract and file evolution are tracked natively through Git history, diffs, and tags.

**Avoid restating spec defaults:** **Rules** **SHOULD NOT** repeat default RFC-0001 mechanics (such as editing only designated output fences, keeping the header and headings read-only, not duplicating `reference` targets, or verifying constraints programmatically). Mention edit boundaries in **Rules** only when extending or overriding the defaults.

**Path resolution:** Relative file paths referenced in **Rules** (or section-level `source` constraints) **SHOULD** resolve relative to the **repository root**. Paths prefixed with `./` or `../` resolve relative to the directory containing the `*.io.md` file.

Implementations **MAY** add custom bold-label fields (for example, **Locale:** or **Target Platform:**) inside the `> [!IMPORTANT]` header block only when a workflow genuinely needs them.

---

## 5. Body Conventions & Fenced Output Best Practice

Because every file defines its own nuances in **Rules**, `*.io.md` does **not** mandate a single body layout. However, the following default convention makes files immediately readable, safe to edit, and easy to parse:

### Default Edit Boundary

- **Designated output fences (writable by default):** A fenced code block (` ```text `, ` ```markdown `, ` ```json `, ` ```yaml `, or 4-backtick ```` fences when output contains inner 3-backtick blocks) is writable by AI when **at least one** of the following holds and it is **not** marked read-only:
  1. It is an empty placeholder fence.
  2. It immediately follows an inline constraint line (e.g., `- **format:** ...`).
  3. It resides in a section explicitly designated as writable by header **Rules**.
  - Designated output fences enable **one-click copy-paste**, keep AI output **visually distinct** from human instructions, and simplify automated extraction.
  - *(A file's **Rules** **MAY** explicitly override this default if a workflow requires unfenced Markdown output.)*
- **Read-only content & human-authored reference fences:** Everything outside designated output fences — the header block, headings, context links, blockquotes, constraint lines, human decision notes, and non-slot code blocks — is **read-only**.
  - When including human-authored reference fences (example JSON, CLI commands, schemas), authors **SHOULD** append `readonly` or `example` to the fence info string (e.g., `` ```json readonly `` or `` ```bash example ``) or explicitly mark non-slot fences read-only in **Rules**.
  - AI agents **MUST NOT** modify fences tagged `readonly` or `example`, nor fences outside designated output slots, unless explicitly instructed by the developer.

### Initial Empty Placeholders

When authoring a new `*.io.md` file (or adding a new section or field), the human declares each AI output slot with an **empty fenced code block** — opening fence on one line and closing fence on the next line (whitespace-only blocks also count as empty). **Any valid Markdown fence info string** may be used (or omitted entirely) to match the expected output type — for example `text`, `markdown`, `json`, `yaml`, `html`, `xml`, or `sh`. Use 4-backtick fences when the generated output may contain inner 3-backtick blocks:

````markdown
## Summary

> Concise one-paragraph overview of the service.

- **format:** `plain-single-paragraph` | **max_chars:** `280`

```text
```

## Release Highlights

> Structured Markdown highlights for the changelog.

```markdown
```

## Metadata Payload

> Machine-readable metadata object.

```json
```
````

- **Any valid info string:** Replace `text` with any valid Markdown info string (`markdown`, `json`, `yaml`, `html`, `xml`, `sh`, etc.), or leave it untyped (` ``` ` followed by ` ``` ` on the next line).
- **Initial state:** Empty fence — explicitly marks an unfulfilled output slot waiting for AI preparation.
- **After the first AI pass:** Populated with the prepared value and never left empty again; subsequent passes update the block in place (unless the developer intentionally clears it to request a fresh generation).
- **Explicit slot contract:** An empty fence clearly tells agents *where* to write without having to guess whether a section accepts output.

### Subsequent Passes & Manual Edits

- **Default (overwrite in place):** When updating a `*.io.md` file on subsequent passes, AI agents overwrite designated output fences **in place** to match current sources and rules, relying on **`git diff`** so the human can review changes and keep or revert manual edits.
- **Opt-in cautious mode:** If a file's **Rules** explicitly request cautious updates (for example, preserving human-edited wording while facts remain accurate, or flagging conflicts before overwriting), agents **MUST** follow those rules instead of blind replacement.

### Optional Composable Primitives

When a file benefits from finer-grained per-section or per-slot instructions, authors **MAY** combine any of these lightweight primitives:

1. **Context Links** — Attach a target or reference URL beneath a heading (e.g., `**URL:** https://example.com/...`).
2. **Annotations & Prompts (`>` blockquote)** — Use blockquotes directly under a heading to capture verbatim human instructions or external prompt text.
3. **Inline Constraint Line** — Place a single visible Markdown bullet line directly beneath the heading or blockquote:
   ```markdown
   - **format:** `plain-single-paragraph` | **max_chars:** `280` | **exclude:** `TermA, TermB`
   ```
   Inline constraint lines are **optional** — omit repeated identical `- **format:**` lines when a uniform format and writable scope for all sections are already declared in **Rules**.
   Optional constraint keys **MAY** include:
   - `format` — Expected representation of the content inside the code fence.
   - `max_chars` / `min_chars` — Character-length bounds of the value (excluding outer code fences).
   - `exclude` — Comma-separated terms or topics that **MUST NOT** appear in the output.
   - `required` — `true` / `false`.
   - `source` — Reference file or URI governing a single section or slot (relative paths resolve per Section 4).
4. **Standard `format` Tokens**

   | Token | Meaning |
   | --- | --- |
   | `markdown` | Standard Markdown (headings, lists, links, multiple paragraphs allowed). |
   | `plain` | Plain text without Markdown syntax; line breaks allowed. |
   | `plain-single-paragraph` | Single flowing plain-text paragraph: **0 internal line breaks**, no bullet lists, no Markdown syntax. |
   | `bullet-list` | Concise Markdown bullet points suitable for quick human review or downstream agent ingestion. |
   | `json` | Syntactically valid JSON. |
   | `yaml` | Syntactically valid YAML. |
   | `url` | A single valid `http://` or `https://` URL. |
   | `reference` | Pointer to another canonical file (e.g., a schema, spec, or changelog); AI **MUST NOT** duplicate its contents inline. |

---

## 6. Normative Agent Behavior

Any AI agent interacting with a `*.io.md` file:

1. **MUST** recognize `*.io.md` files by extension and read the **entire `> [!IMPORTANT]` header block** before processing, transforming, or editing the file.
2. **MUST** avoid guessing missing contracts: if a `*.io.md` file lacks a valid header or its instructions are contradictory or ambiguous, the agent **SHOULD** ask the developer for clarification before editing.
3. **MUST NOT** modify the header block, human-owned structure outside designated output fences, any fence tagged `readonly` or `example`, or any non-slot code block **unless explicitly instructed by the developer** in the current request.
4. **SHOULD** write prepared output only inside designated output fenced blocks (` ``` `) so responses are clearly distinguishable and easy to copy-paste (unless **Rules** or the developer explicitly specifies otherwise). Agents **MUST** fill existing empty placeholder fences, **MUST NOT** insert new output fences into sections that do not declare one unless permitted by **Rules** or explicitly instructed, and on subsequent passes **SHOULD** overwrite designated output fences in place (relying on `git diff` for human review) unless **Rules** opt into cautious updates.
5. **MUST** satisfy all **Rules** (including any referenced source files or scope limits) and section-level constraints (`format`, `max_chars`, `exclude`, etc.).
6. **MUST**, when a developer explicitly overrides a header rule or read-only section, keep the override strictly scoped to what was requested and leave every other rule intact.
7. **SHOULD** verify deterministic constraints **programmatically** rather than by LLM token estimation — LLMs cannot reliably count characters (`max_chars` / `min_chars`) or guarantee strict syntax on their own. When shell or scripting tools are available, agents **SHOULD** run a quick check for `max_chars` / `min_chars`, line breaks (`plain-single-paragraph`), `exclude` terms, JSON/YAML validity, and balanced fences before finishing; when execution tools are unavailable, agents **SHOULD** state that those checks were not programmatically verified.
8. **SHOULD NOT**, when authoring or scaffolding a new `*.io.md` file, restate RFC-0001 defaults inside **Rules**; keep **Rules** focused on file-specific grounding sources, scope, domain quality rules, and any explicit overrides.
9. **MUST**, when reading or consuming a `*.io.md` file as input to a downstream task, use the `> [!IMPORTANT]` header for **Purpose** and scope boundaries, use headings as semantic keys, and treat designated output fenced blocks (plus `format: reference` targets) as the authoritative prepared payload (unless **Rules** explicitly declare unfenced output). Consuming agents **MUST NOT** treat `>` authoring prompts, inline constraint lines, or `readonly`/`example` fences as prepared output data, and **MUST** treat empty placeholder fences as unpopulated/missing data rather than fabricating values or interpreting them as "none" (flagging missing data to the developer when needed).

### Recommended `AGENTS.md` Snippet

Repositories adopting this RFC can include this concise rule in `AGENTS.md`:

```markdown
## Human-AI Interface Files (`*.io.md`)

- **MUST** read and follow [RFC-0001](https://raw.githubusercontent.com/ricebean-net/rfcs/main/rfcs/0001-human-ai-markdown-interfaces.md) before processing or editing any `*.io.md` file; if you cannot access the spec or a requirement is ambiguous, ask the developer before editing.
```

For offline, CI, or air-gapped environments where remote URLs are unreachable, vendor `0001-human-ai-markdown-interfaces.md` locally in the repository (for example, under `docs/rfcs/`) and point the `AGENTS.md` link to the local file instead of the remote URL.

---

## 7. Worked Examples

The three examples below illustrate how the same 2-field header and fenced AI output apply across different human ↔ AI and AI ↔ AI workflows.

### Example 1: `RELEASE_BRIEF.io.md` (Constrained Publishing Brief)

````markdown
> [!IMPORTANT]
> **Purpose:** Prepare consistent release communication copy for human review and publishing.
>
> **Rules:**
> - Ground all claims in `CHANGELOG.md` and `README.md`.
> - Only announce features present in the latest `CHANGELOG.md` entry.
> - Keep tone factual and concise; avoid hype adjectives.

## Release Summary

> Short Markdown overview for the release announcement page.

- **format:** `markdown`

```markdown
**v2.4.0** adds streaming CSV exports, configurable retry backoff, and improved diagnostic logging for webhook deliveries.
```

## Social Teaser

> Single-paragraph announcement suitable for microblogging platforms.

- **format:** `plain-single-paragraph` | **max_chars:** `280` | **exclude:** `beta, experimental`

```text
v2.4.0 is out with streaming CSV exports, configurable retry backoff, and clearer webhook delivery logs. Full release notes and upgrade details are available in our changelog.
```

## Full Release Notes

> Canonical list of all changes for this release.

- **format:** `reference`

- **Source of truth:** [CHANGELOG.md](CHANGELOG.md)
````

### Example 2: `SYSTEM_FACTS.io.md` (Cross-Repo AI-to-AI Factsheet Export)

````markdown
> [!IMPORTANT]
> **Purpose:** Export verified runtime and architecture facts from this service repository for a downstream documentation agent updating the central service catalog.
>
> **Rules:**
> - Only state facts verified directly in `cmd/service/main.go`, `config/defaults.yaml`, and `deploy/regions.tf`.
> - Populate every section with concise, strictly factual Markdown bullet points.
> - Keep team ownership, billing, and organizational policies out of scope.

## Runtime & Interface

```markdown
- Stateless HTTP service exposing JSON endpoints on the port configured via `PORT`.
- Emits structured JSON logs to `stdout` (`method`, `path`, `status`, `duration`).
```

## Dependencies & Storage

```markdown
- Zero external database or object-storage attachments; all request state is ephemeral.
- Uses outbound HTTPS calls only when explicitly configured via runtime settings.
```

## Deployment Footprint

```markdown
- Deployed as autoscaling containers across the regions listed in `deploy/regions.tf`.
- Scales to zero when idle with no persistent volumes attached.
```
````

### Example 3: `DESIGN_REVIEW.io.md` (Iterative Human-AI Review Collaboration)

````markdown
> [!IMPORTANT]
> **Purpose:** Collect structured AI review findings against human-defined criteria while keeping human decisions strictly untouched.
>
> **Rules:**
> - Ground findings in `src/scheduler/` and `docs/architecture.md`.
> - Reference concrete file paths or symbols for every finding.
> - Flag unknowns explicitly instead of assuming intent.

## Retry & Backoff Strategy

### Criteria

- Retries must be bounded, idempotent, and safe under concurrent workers.

### Findings

- **format:** `bullet-list`

```markdown
- `src/scheduler/worker.go` caps retries at 3 attempts with exponential backoff.
- No jitter is currently applied, which may synchronize retries after transient outages.
```

### Decision

- *(Pending human review.)*
````

---

## 8. Validation & Tooling *(Non-Normative)*

Adoption of `*.io.md` requires **zero mandatory tooling** on Day 1. Because LLM token estimation cannot guarantee exact character counts or strict syntax, programmatic checks — either ad-hoc scripts run by an agent or lightweight CI linters — provide reliable verification when needed:

1. Every `*.io.md` file begins on line 1 with a `> [!IMPORTANT]` header block containing **Purpose:**.
2. All fenced code blocks are balanced and properly nested.
3. Unfulfilled empty placeholder fences can be flagged as a pre-publish check (ensuring every declared slot has been populated).
4. Any declared per-section constraints on designated output fences are satisfied:
   - `plain-single-paragraph`: `0` internal newlines, no Markdown bullets/headings/links.
   - `max_chars` / `min_chars`: Unicode character length within bounds.
   - `exclude`: forbidden terms absent (case-insensitive).
   - `json` / `yaml`: valid syntax.
   - `url`: valid `http://` or `https://` URL.
5. Optional Git-diff guard flagging modifications outside designated output fences (including edits to `readonly` or `example` reference blocks) when executed inside automated pipelines.

---

## 9. Open Questions

Items to evaluate as this draft matures:

1. **Filename suffix ergonomics:** Evaluate how `*.io.md` behaves with existing IDE plugins, linters, and file-type associations across repositories.
2. **Constraint syntax:** Confirm whether visible inline Markdown lines scale comfortably or if small per-section YAML blocks work better for richer rules.
3. **Reference validator:** Build a tiny zero-dependency validator once real-world usage clarifies which checks provide the highest value.
4. **Optional header extensions:** Evaluate whether real-world usage justifies standardizing optional header fields such as **Locale:** or a dedicated **Sources:** list.
