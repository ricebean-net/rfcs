---
purpose: >
  Prepare consistent release communication copy for human review and publishing.
rules:
  - Ground all claims in CHANGELOG.md and README.md.
  - Only announce features present in the latest CHANGELOG.md entry.
  - Only update fenced value blocks below non-reference sections.
  - Keep tone factual and concise; avoid hype adjectives.
  - Do not duplicate the full changelog when format is reference.
---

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
