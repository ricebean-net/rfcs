> [!IMPORTANT]
> **Purpose:** Prepare copy-pasteable listing, documentation, and profile fields for DocRender Cloud on the API Portal so the developer can publish updates manually with consistent product copy.
>
> **Rules:**
> - Ground product, endpoint, parameter, and region claims in `README.md`, `openapi.yaml`, `PRIVACY_FACTS.io.md`, and `deploy/variables.tf`.
> - Scope strictly to DocRender Cloud (`docrender-cloud`): never attribute self-hosted `../docrender` features (`html2img`, direct printer forwarding, browser UI) to DocRender Cloud; mention self-hosted editions only as separate products.

# Hub Listing

**Portal Publish URL:** https://portal.example.com/studio/api_0123456789/publish

---

## General

**Tab URL:** https://portal.example.com/studio/api_0123456789/publish/general

### Short Description

> Describe the API in a few plain text words. Used for the API's card on the API Hub and at the API listing's page.

- **format:** `plain-single-paragraph` | **max_chars:** `150`

```text
Convert PDFs and PNGs into crisp monochrome raster images via a fast, stateless serverless API.
```

### Long Description

> Describe your API in more detail. Markdown is accepted. This will appear below the short description on the API listing's Endpoints tab. Use the Docs tab to provide additional API information on the API listing's About tab.

- **format:** `markdown`

```markdown
**Convert standard PDF documents and PNG images into exact monochrome raster output via a single REST API.**

Maintaining custom font installations, layout engines, and native device command templates across fleets is brittle. **DocRender Cloud** turns standard **PDF documents** and **PNG images**—with custom typography, Unicode text, and rich vector graphics—into deterministic 1-bit monochrome raster payloads ready for downstream workflows.

### Available Endpoints
- **`POST /v1/pdf2raster`** — Convert single- or multi-page PDFs (accepts either `url` (`http`/`https`) or `dataBase64`, mutually exclusive) at `1..1200` DPI (e.g., `203` or `300` DPI) with optional counter-clockwise rotation (`Rotate0`, `Rotate90`, `Rotate180`, `Rotate270`).
- **`POST /v1/png2raster`** — Convert PNG images (accepts either `url` (`http`/`https`) or `dataBase64`, mutually exclusive) with alpha-over-white compositing and optional counter-clockwise rotation.
- **`GET /version`** — Public metadata endpoint (no auth required) returning API service name, version, and commit ID.
- **`GET /status`** — Public health endpoint (no auth required) returning service health and uptime metadata.

### Why DocRender Cloud?
- **Fast serverless Go engine:** Low cold-start latency, deployed across 4 managed container regions (`eu-west-1`, `us-east-1`, `us-west-1`, `ap-east-1`).
- **Stateless & transient processing:** PDFs and PNGs are streamed in memory and converted directly to `text/plain` raster output—no document data is persisted on disk.
- **Reliable developer experience:** Accepts payloads up to **50 MiB** and returns standardized **RFC 7807** (`application/problem+json`) error responses.

### Support & Resources
- **Full guide & Quick Start:** See the **About** tab for the complete README, `curl` examples, and public test assets.
- **Technical support & Enterprise inquiries:** [example.com/support](https://example.com/support) (or use the **Contact Provider** button on the portal).
- **Documentation & sample assets:** [docs.example.com](https://docs.example.com/) and [assets.example.com/samples](https://assets.example.com/samples/).
- **Self-hosted Community & Enterprise Editions:** Need **HTML/CSS/JS rendering (`html2img`)**, an interactive browser UI, direct **printer forwarding**, or commercial on-premise licensing? Visit [example.com/docrender](https://example.com/docrender).
```

### Website

> Optional. Product or organization website URL displayed under Resources ("Product Website") on the API listing's sidebar.

- **format:** `url` | **required:** `false`

```text
https://example.com/docrender
```

### Terms of Use

> Optional. Plain-text terms governing API usage in addition to the API Portal Terms of Service.

- **format:** `plain` | **required:** `false`

```text
By subscribing to or calling the DocRender Cloud API via the API Portal, you agree to the following terms in addition to the portal Terms of Service:

1. Stateless, Transient Processing: Submitted PDFs, PNGs, fetched URL contents, and generated raster outputs are processed transiently in memory solely to fulfill your request. DocRender Cloud does not intentionally retain or store submitted documents.
2. Permitted Inputs & Limits: You must have the right to access and transmit any document or image supplied via dataBase64 or url. Only http:// and https:// URLs are accepted; payloads are limited to 50 MiB and dotsPerInch must be between 1 and 1200.
3. Fair & Lawful Use: Do not use the API to fetch unauthorized or malicious targets, abuse rate limits, or disrupt service availability. Usage is governed by your active subscription plan quota.
4. No Direct Device Delivery: This cloud API returns raster payload text (text/plain). You are responsible for transmitting the output to downstream devices and verifying legibility before production runs.
5. Service Provided "As Is": Unless covered by a separate commercial agreement or SLA, the service is provided without warranty of uninterrupted availability.

For full legal, privacy, security, and support information:
- Legal Notice: https://example.com/legal-notice
- Privacy Policy: https://example.com/privacy-policy
- Security Policy: https://example.com/security-policy
- Support & Enterprise Inquiries: https://example.com/support
```

---

## Definitions

**Tab URL:** https://portal.example.com/studio/api_0123456789/publish/definitions

> Endpoint definitions, schemas, security rules, and example payloads are managed via OpenAPI import under **Definitions → CI/CD → Import OpenAPI**.

- **format:** `reference` | **source:** `openapi.yaml`

- **OpenAPI Source of Truth:** [openapi.yaml](openapi.yaml) (upload directly under **CI/CD → Import OpenAPI**; after importing, verify the **Gateway** Base URL was not overwritten by `servers[0].url`).
- **API ID:** `api_0123456789`
- **API Version ID:** `apiversion_0123456789`

---

## Docs

**Tab URL:** https://portal.example.com/studio/api_0123456789/publish/docs

> Adding a README: Provide a concise guide covering capabilities, limits, endpoints, and quick-start examples to help developers adopt your API.

- **format:** `markdown`

````markdown
# DocRender Cloud API

Convert **PDF documents** and **PNG images** into deterministic, 1-bit monochrome raster payloads via a fast, stateless REST API.

## Limits & Input Rules

| Constraint | Value |
| --- | --- |
| **Max payload / download size** | `50 MiB` (request body and fetched URL response) |
| **Allowed URL schemes** | `http://` and `https://` only |
| **Input exclusivity** | Exactly one of `url` or `dataBase64` (sending both or neither returns HTTP `400`) |
| **PDF resolution (`dotsPerInch`)** | Integer `1` to `1200` (common: `203` or `300`) |
| **Supported orientations** | `Rotate0` (default), `Rotate90`, `Rotate180`, `Rotate270` (counter-clockwise) |
| **Output format** | `text/plain` monochrome raster payload |
| **Error format** | RFC 7807 `application/problem+json` |

## Endpoints

- **`POST /v1/pdf2raster`** — Converts a PDF document (`dotsPerInch` required, plus `url` or `dataBase64` and optional `orientation`) into one raster block per page.
- **`POST /v1/png2raster`** — Converts a PNG image (`url` or `dataBase64` and optional `orientation`) with alpha-over-white compositing into a raster block.
- **`GET /version`** — Always public. Returns service metadata (`appName`, `appVersion`, `commitId`).
- **`GET /status`** — Always public. Returns operational status (`status`, `startTime`, `duration`, `version`).

## Quick Start (`curl`)

### 1. Convert a PDF by URL

```bash
curl --request POST \
  --url https://api.portal.example.com/v1/pdf2raster \
  --header 'Accept: text/plain' \
  --header 'Content-Type: application/json' \
  --header 'x-api-key: YOUR_API_KEY' \
  --data '{
    "url": "https://assets.example.com/samples/document-4x6.pdf",
    "dotsPerInch": 203,
    "orientation": "Rotate0"
  }' \
  --output output-raster.txt
```

### 2. Convert a PNG by URL (rotated 90° counter-clockwise)

```bash
curl --request POST \
  --url https://api.portal.example.com/v1/png2raster \
  --header 'Accept: text/plain' \
  --header 'Content-Type: application/json' \
  --header 'x-api-key: YOUR_API_KEY' \
  --data '{
    "url": "https://assets.example.com/samples/graphic-4x3.png",
    "orientation": "Rotate90"
  }' \
  --output output-png-raster.txt
```

## Error Handling

Errors follow **RFC 7807** (`Content-Type: application/problem+json`):

```json
{
  "status": 400,
  "title": "Bad Request",
  "type": "/v1/pdf2raster",
  "detail": "dotsPerInch must be between 1 and 1200, got 0"
}
```

## Resources & Support

- **Support & Enterprise Licensing:** [https://example.com/support](https://example.com/support)
- **Product Hub:** [https://example.com/docrender](https://example.com/docrender)
- **Documentation & Examples:** [https://docs.example.com/](https://docs.example.com/)
- **Privacy Policy:** [https://example.com/privacy-policy](https://example.com/privacy-policy)
- **Security Policy:** [https://example.com/security-policy](https://example.com/security-policy)
- **Legal Notice:** [https://example.com/legal-notice](https://example.com/legal-notice)
````

---

# Product Profile

**Profile Settings URL:** https://portal.example.com/console/100001/settings

## Settings

### About

> Introduce yourself and provide information about your online presence, sharing details about where others can connect with you across various platforms on the web.

- **format:** `plain-single-paragraph` | **max_chars:** `500`

```text
DocRender by ExampleSoft helps teams convert standard PDF and PNG assets into print-ready monochrome raster output without maintaining local rendering stacks. On this portal, DocRender Cloud handles stateless PDF and PNG conversion. Need HTML rendering, direct printer forwarding, a browser UI, or commercial licensing? See our self-hosted editions. Product: https://example.com/docrender | Docs: https://docs.example.com/ | Support: https://example.com/support
```

---

# Organization Profile (ExampleSoft)

**Organization Settings URL:** https://portal.example.com/console/100000/settings

## Settings

### About

> Introduce yourself and provide information about your online presence, sharing details about where others can connect with you across various platforms on the web.

- **format:** `plain-single-paragraph` | **max_chars:** `500` | **exclude:** `LegacySuite`

```text
ExampleSoft is an independent software engineering company building reliable developer utilities, automation tools, and DocRender (Cloud and self-hosted monochrome raster rendering). Support requests go directly to the engineers who build and maintain our software. Website: https://example.com | DocRender: https://example.com/docrender | GitHub: https://github.com/example-org | Support: https://example.com/support
```
