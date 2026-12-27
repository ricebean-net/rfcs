---
purpose: >
  Collect structured AI review findings against human-defined criteria
  while keeping human decisions strictly untouched.
rules:
  - Ground findings in src/scheduler/ and docs/architecture.md.
  - Only write inside the fenced code block under each `### Findings` section.
  - Never modify `### Criteria` or `### Decision` sections.
  - Reference concrete file paths or symbols for every finding.
  - Flag unknowns explicitly instead of assuming intent.
---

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
