---
purpose: >
  Export verified runtime and architecture facts from this service repository
  for a downstream documentation agent updating the central service catalog.
rules:
  - Only state facts verified directly in cmd/service/main.go, config/defaults.yaml, and deploy/regions.tf.
  - Write concise, factual bullet points inside each section's code block only.
  - Keep team ownership, billing, and organizational policies out of scope.
---

## Runtime & Interface

- **format:** `bullet-list`

```markdown
- Stateless HTTP service exposing JSON endpoints on the port configured via `PORT`.
- Emits structured JSON logs to `stdout` (`method`, `path`, `status`, `duration`).
```

## Dependencies & Storage

- **format:** `bullet-list`

```markdown
- Zero external database or object-storage attachments; all request state is ephemeral.
- Uses outbound HTTPS calls only when explicitly configured via runtime settings.
```

## Deployment Footprint

- **format:** `bullet-list`

```markdown
- Deployed as autoscaling containers across the regions listed in `deploy/regions.tf`.
- Scales to zero when idle with no persistent volumes attached.
```
