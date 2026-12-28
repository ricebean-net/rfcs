> [!IMPORTANT]
> **Purpose:** Provide verified, technical privacy and data-handling facts for DocRender Cloud (`docrender-cloud`) so the developer or any external agent can generate privacy policy sections, DPAs, and compliance documents.
>
> **Rules:**
> - Where possible, ground every bullet point strictly in repository sources (`internal/server/server.go`, `internal/source/source.go`, `internal/render/pdf.go`, `internal/config/config.go`, `Dockerfile`, `deploy/main.tf`, `deploy/variables.tf`, `openapi.yaml`, `README.md`).
> - Explicitly mark any external platform behavior not verifiable from this repository (such as managed hosting or API gateway default log retention) as requiring manual verification rather than guessing.
> - Populate every section with concise, strictly factual Markdown bullet points; each bullet point must represent one concrete fact to note in privacy documentation.
> - Scope strictly to DocRender Cloud (`docrender-cloud`): exclude site-wide legal boilerplate (controller identity, data subject rights, website cookies, support portal terms) and never attribute self-hosted `../docrender` features (`html2img`, direct printer forwarding, browser UI) to `docrender-cloud`.

## Data Processing Lifecycle

> How requests and document payloads enter, move through, and leave DocRender Cloud.

```markdown
- Clients send JSON requests containing either a `dataBase64` payload or a caller-supplied `http://`/`https://` `url` to `POST /v1/pdf2raster` or `POST /v1/png2raster` (`internal/server/server.go`, `openapi.yaml`).
- When `url` is supplied, `internal/source/source.go` fetches the remote resource directly over HTTP/HTTPS into memory with a 50 MiB response limit.
- PDFs and PNGs are rendered transiently in memory via `internal/render/pdf.go` and image decoders without writing submitted documents to persistent storage.
- Generated `text/plain` monochrome raster output is returned directly in the HTTP response body, after which request buffers are eligible for garbage collection.
```

## Categories of Data Processed

> Types of data touched during request handling (customer payloads, parameters, operational metadata, auth headers) and their purpose.

```markdown
- Submitted PDF documents and PNG images (supplied via `dataBase64` or fetched from caller-provided URLs), processed solely to generate the requested raster output.
- Rendering parameters (`dotsPerInch`, `orientation`) used to control output resolution and rotation (`openapi.yaml`).
- Standard HTTP request metadata (method, path, response status, latency, request size) handled during routing and error reporting (`internal/server/server.go`).
- API gateway authentication headers consumed at the edge to validate subscription quotas; application handlers do not persist caller credentials.
```

## Logging & Telemetry

> What the application, managed hosting platform, and API gateway log vs. never log, plus cookies, trackers, and third-party SDKs.

```markdown
- The Go application writes structured operational logs (startup metadata, HTTP status, errors) to `stdout`/`stderr` and does not log raw `dataBase64` payloads or generated raster bodies (`internal/server/server.go`).
- The service sets no cookies, embeds no analytics trackers, and includes no third-party telemetry SDKs in the container image (`Dockerfile`).
- Error responses return RFC 7807 `application/problem+json` messages with validation context rather than document contents.
- Default HTTP access logging behavior of the managed container hosting platform and external API gateway is not defined in this repository *(Requires manual verification)*.
```

## Sub-Processors & Data Residency

> Infrastructure providers, external gateways, conditional caller-specified URL fetches, active routing regions, and deployed regions.

```markdown
- Compute workloads are deployed on managed container hosting across the regions declared in `deploy/variables.tf` (`eu-west-1`, `us-east-1`, `us-west-1`, `ap-east-1`).
- Traffic from marketplace subscribers enters through an external API gateway before being routed to the regional service deployment (`README.md`).
- Outbound HTTPS/HTTP connections occur only when a caller supplies a `url` input; the destination host is chosen solely by the caller (`internal/source/source.go`).
- Exact regional routing and failover policies configured at the external API gateway are outside this repository *(Requires manual verification)*.
```

## Technical & Organizational Measures

> Verified security, isolation, validation, authentication, container hardening, and CI/CD controls protecting processed data.

```markdown
- Request bodies and fetched remote resources are capped at 50 MiB, and URL fetching restricts schemes strictly to `http://` and `https://` (`internal/source/source.go`, `internal/config/config.go`).
- Exactly one of `url` or `dataBase64` is permitted per request, and `dotsPerInch` is bounded to integers `1..1200` (`internal/server/server.go`).
- The production container runs as a non-root user on a minimal base image with no persistent volumes attached (`Dockerfile`, `deploy/main.tf`).
- Public endpoints are limited to `GET /version` and `GET /status`; conversion endpoints expect gateway-authenticated requests (`openapi.yaml`).
```

## Data Retention & Deletion

> Retention duration and disposal behavior for payloads, generated outputs, application/platform logs, and gateway logs.

```markdown
- Submitted PDFs, PNGs, fetched URL contents, and generated raster outputs are held transiently in memory only for the duration of the HTTP request and are not stored on disk.
- No database, cache, or object-storage bucket is provisioned by `deploy/main.tf` for customer payloads.
- Default log retention period and deletion schedule for the managed container hosting platform are not configured in Terraform *(Requires manual verification)*.
- Request/response retention policies and deletion workflows at the external API gateway are governed by the gateway provider's settings *(Requires manual verification)*.
```
