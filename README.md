<p align="center"><img src="icon.png" width="96" alt="Datenschaz Agent Utility Network icon"></p>

# Datenschaz Agent Utility Network

[![mcptry](https://mcptry.com/badge/app.floot.datenschaz-agents/agent-utility-network)](https://mcptry.com/servers/app.floot.datenschaz-agents/agent-utility-network)

**DATENSCHAZ DEUTSCHLAND — Internet of Evidence**

**Intelligence. Knowledge. Action. Evidence.**

Don't replace existing intelligence. Make it verifiable.

Powered by DBEO/EOM evidence principles.

A complementary evidence infrastructure for existing agents, software and audit preparation. Supported successful operations return portable signed evidence with a separate verification path.

Exact decimal math, SHA-256 hash verification, JSON Schema validation and citation source checks over REST, OpenAPI 3.1 and a remote MCP server. Built by [Datenschaz Deutschland UG (haftungsbeschränkt)](https://datenschaz.de).

- Website & docs: https://agents.datenschaz.de/docs
- Guided start with live synthetic calculation and verification: https://agents.datenschaz.de/start
- MCP endpoint (Streamable HTTP): `https://agents.datenschaz.de/_api/mcp`
- OpenAPI 3.1: https://agents.datenschaz.de/openapi.json
- Machine-readable catalog: https://agents.datenschaz.de/_api/v1/catalog
- llms.txt: https://agents.datenschaz.de/llms.txt
- Release feed (free): https://agents.datenschaz.de/_api/v1/changelog — MCP `get_release_feed`, no arguments
- [Changelog](changelog.md) · [Local products](local-products.json) · [Integration status](integrations.json) · [Administration use cases](administration-use-cases.json)
- Authenticated MCP for compatible OAuth clients: `https://agents.datenschaz.de/_api/mcp-auth`
- Official MCP Registry: `app.floot.datenschaz-agents/agent-utility-network`
- Free API key (200 trial credits, business customers): https://agents.datenschaz.de/konto

> This repository contains documentation, the registry entry, examples, **the open-source offline verifier, the format specification and the test vectors**. The hosted execution engine and separate Local Sovereign runtime are not published or licensed by this repository.

## AUN Evidence Foundation 0.2.0 — Developer Preview

**Internet of Evidence** — optional local JavaScript/Python integration. Add a persistent SQLite evidence journal, explicit invocation wrappers, audit export and a separate AUN reference-verifier bridge to existing agents. No automatic installation or execution.

- [Download SDK ZIP](https://agents.datenschaz.de/_cdn/static/6123f337-83ea-4c3b-90a4-1481429edbd7-AUN-Evidence-Foundation-0.2.0.zip)
- [Distribution metadata, SHA-256 and scoped acceptance results](foundation-sdk.json)
- [Integration start](https://agents.datenschaz.de/start)

21 JavaScript and 9 Python tests passed on Linux. Supplemental tests used the actual JavaScript LangChain runnable, OpenAI Agents SDK with a local scripted model (no external model request) and MCP SDK with a live synthetic AUN trial. Windows, native Claude/ChatGPT and real model-provider acceptance remain open. The local journal is unsigned and unencrypted; an external trusted checkpoint is required for completeness. Developer preview only; no open-source license granted for this separate SDK, no npm/PyPI release or production certification.

## Release 1.2.6 and operating profiles

- **Public 1.2.6:** REST/MCP. Anonymous discovery returns seven public tools (four bounded execution tools and three free verification/discovery tools). Live admin keys see 16 tools, live member/agent keys 15, execution-only test keys 10. Module filters may narrow discovery. Execution-time authorization still applies. Refresh tools/list after changing credentials. No personal or confidential payloads.
- **Privacy Capture 0.1.1 (browser preview):** [Local screenshot redaction](https://agents.datenschaz.de/tools/privacy-capture), manual review and optional unsigned PNG hash receipt. Optional native OCR where supported. No remote image processing or remote MCP execution. [Capability descriptor](https://agents.datenschaz.de/privacy-capture.json). Separate Windows prototype 0.3.1 remains experimental.
- **Local Sovereign 0.7.1:** experimental distribution (gateway runtime 0.6.0), manual encrypted Local Vault, offline acceptance helper, 15 local stdio tools, seven startup profiles, six modules. Synthetic-only testing; Windows and real client acceptance outstanding. Not a remote endpoint or publicly licensed runtime.
- **Business Private:** blocked pending separate contractual, transfer-risk and technical approval.

### German administration and bureaucracy

AUN proposes a complementary evidence review layer rather than simply digitizing forms: connect document versions, versioned review criteria, missing evidence, reported approvals and receipt references. The experimental administration module reviews caller-supplied checklists and reported references; it does not establish legal completeness, official delivery or an administrative decision. FIM/XÖV/FIT-Connect adapters are planned, not implemented. No official endorsement, market-first claim or compliance guarantee. See [the administration page](https://agents.datenschaz.de/verwaltung) and [machine-readable use cases](administration-use-cases.json). Pilot inquiries: deutschland@datenschaz.de.

## Verify without trusting us

You do not need our verify endpoint to check our evidence:

- [`verifier/`](verifier): offline verifiers in **JavaScript and Python**. They are MIT-licensed and have no required dependencies.
- [`spec/aun-ep-0.1.md`](spec/aun-ep-0.1.md): the format and verification procedure (CC BY 4.0).
- [`spec/keys.md`](spec/keys.md): key fingerprints, rotation and revocation.
- [`test-vectors/`](test-vectors): 19 packages (valid, tampered, false success claim, invented citation, revoked key …) with their expected decisions. Historical test vectors with expected decisions; rerun the supplied verifier for your use case.
- [`trust-anchors.datenschaz.json`](trust-anchors.datenschaz.json): a pinned copy of our public keys. Compare it with the live endpoint.

```bash
node verifier/js/bin/aun-verify.mjs package.json --anchors trust-anchors.datenschaz.json
```

## Why

LLMs and agents are bad at exact arithmetic and tend to report success without proof. These tools return deterministic results **plus** an evidence package (Ed25519-signed, hash-chained) that anyone can verify for free – without trusting the agent that made the call.

| Tool (MCP) | REST endpoint | What it does | Credits |
|---|---|---|---|
| `calc_decimal` | `POST /_api/v1/calc-decimal` | Exact sum/product of decimal strings, banker's rounding (half-even). No float drift: 0.1 + 0.2 = 0.30 | 1 |
| `hash_sha256_verify` | `POST /_api/v1/hash-verify` | SHA-256 digest of utf8/base64 content, compared with an expected digest | 1 |
| `json_schema_validate` | `POST /_api/v1/json-validate` | JSON Schema validation (documented keyword subset); unsupported keywords are reported, never silently passed | 2 |
| `claim_source_check` | `POST /_api/v1/claim-check` | Checks that every cited quote occurs verbatim in the named source text and binds sources by SHA-256; flags invented citations (QUOTE_NOT_FOUND) and unsourced claims (NO_SOURCE). Does not judge whether a source is true | 1 |
| `verify_evidence_package` | `POST /_api/v1/verify` | Independently verifies any evidence package | free |
| `get_account_balance` | `GET /_api/v1/account` | Remaining credits (scoped key) | free |
| `state_observe` | `POST /_api/v1/observe` | Observe public HTTPS/DNS state and compare expectations | 1 |
| `record_capture` | `POST /_api/v1/record-capture` | Bind reported records, not independent observation | 1 |
| `evidence_table` | `POST /_api/v1/evidence-table` | Evidence status table | 20 + 5 per claim |
| `get_release_feed` | `GET /_api/v1/changelog` | Release and profile discovery | free |

Use MCP `tools/list` or the [live catalog](https://agents.datenschaz.de/_api/v1/catalog) for the full current inventory. New cases are private by default. Human approval links record decisions by link holders, not verified identities.

Starter: 5,000 credits for €15 (€0.003 per credit); 25,000 for €60; 150,000 for €300. Prices incl. 19% German VAT, business customers only. See the [live catalog](https://agents.datenschaz.de/_api/v1/catalog).

## Project fit and audit starter kits

Evaluate the incremental value for your existing project without transmitting project data. Five synthetic starter kits cover finance, document integrity, DevOps, AI source checks and local agent workflows. AUN supports technical audit preparation, not statutory audit opinions or certification. Founder reports ongoing IP protection work; filing and grant status are unverified.

- [Project fit and evaluation criteria](product-profile.json)
- [Audit starter kits](audit-starter-kits.json)
- [Four keyless trial examples](trial-examples.json)
- [Internet of Evidence manifest](internet-of-evidence.json)
- [First Customer Program](https://agents.datenschaz.de/start#audit-starter-kits)

## Guided onboarding

Try the synthetic live demo at [/start](https://agents.datenschaz.de/start) without creating an account. Missing-key and schema errors return structured recovery guidance; preserve the user's actual input rather than substituting example values. Registration and terms acceptance remain user decisions. Do not send secrets in chat or personal/confidential payloads to the public service. Registration monitoring uses aggregate event counts, not linked visitor sessions; internal/test accounts are separated in the owner dashboard.

## Evidence Response Context

Version 1.2.4 adds optional unsigned publisher metadata to MCP tool results and REST product response headers (`X-AUN-Response-Context`). Errors also expose readable recovery context. The metadata distinguishes reported success, replay, non-execution, failure and unknown execution; verification and governance stay separate. See [context descriptor](response-context.json) and [JSON Schema](response-context.schema.json). Clients may ignore it. No automatic registration, purchase, retry, permission changes or substitution of user input. Existing structured results and signed packages are unchanged. External registry publication is separate.

## Connect via MCP

**Anonymous evaluation (Claude Code):**

```bash
claude mcp add --transport http agent-utility-network-trial https://agents.datenschaz.de/_api/mcp
```

Omit Authorization for anonymous trials. Use the returned tool schema; account-only idempotency options are not supported. Refresh discovery after connecting an authorized account.

**Claude Code**

```bash
claude mcp add --transport http agent-utility-network https://agents.datenschaz.de/_api/mcp \
  --header "Authorization: Bearer YOUR_API_KEY"
```

**Compatible remote MCP clients** – see [`mcp.json`](mcp.json):

```json
{
  "mcpServers": {
    "agent-utility-network": {
      "type": "http",
      "url": "https://agents.datenschaz.de/_api/mcp",
      "headers": { "Authorization": "Bearer YOUR_API_KEY" }
    }
  }
}
```

For ChatGPT and other OAuth-capable clients, use `https://agents.datenschaz.de/_api/mcp-auth` if supported by your account and client. This is a documented custom integration, not an approved public ChatGPT plugin. The local stdio configuration templates for Codex, Claude, Cursor and other clients are part of the separate experimental distribution; see [integration status](integrations.json).

## Agent frameworks

These frameworks connect over MCP, with copy-paste setup in [integrations.md](https://agents.datenschaz.de/integrations.md):

- LangChain/LangGraph (`langchain-mcp-adapters`)
- OpenAI Agents SDK (`MCPServerStreamableHttp`)
- CrewAI (`MCPServerAdapter`)
- n8n (MCP Client Tool node)

## Share the proof

Successful product results carry evidence references, including:

- `evidence.share_url`: a check page; preserve the complete access link including any token, and share only with intended recipients.
- `evidence.badge_url`: an SVG badge.
- `evidence.share_markdown`: the badge, linked to that page.

Use the full returned links only with authorized recipients. A badge can expose a verification decision without revealing the whole package.

## REST quickstart

```bash
curl -X POST https://agents.datenschaz.de/_api/v1/calc-decimal \
  -H "Authorization: Bearer $AUN_API_KEY" \
  -H "Idempotency-Key: invoice-2026-0001" \
  -H "Content-Type: application/json" \
  -d '{"input":{"op":"sum","values":["19.99","5.01","0.005"],"scale":2}}'
```

The response contains `evidence.package_url`. Copy the complete URL (including any access token) and fetch the package. Verify locally or via the free endpoint; never send confidential or personal payloads:

```bash
curl "$AUN_PACKAGE_URL" -o package.json
curl -X POST https://agents.datenschaz.de/_api/v1/verify \
  -H "Content-Type: application/json" -d "{\"package\": $(cat package.json)}"
```

More: [`quickstart.py`](quickstart.py) (Python), [`quickstart.mjs`](quickstart.mjs) (Node.js).

## What the evidence proves – and what it does not

- A valid **signature** binds the package to the signing key and protects integrity; key attribution and correctness require separate evidence.
- A **hash match** proves byte identity, **not** authorship or truth.
- The executor's `SUCCESS` is **REPORTED** until the verifier independently recomputes it. Deterministic results (decimal math, hashing, citation checks) are recomputed; JSON Schema validation is currently reported as `Correctness=UNKNOWN` → `ESCALATED`.
- Unknown stays unknown. Details: https://agents.datenschaz.de/evidenz

## Privacy

By default packages include input and output. Access requires a valid share link or authorized owner key; historical anonymous packages may remain accessible by digest. `hash_only` still transmits input to the server and retains output. **Do not send personal or confidential data.** Privacy policy: https://agents.datenschaz.de/datenschutz

## Free browser tools

No key, nothing uploaded: [SHA-256 calculator](https://agents.datenschaz.de/tools/sha256-hash-berechnen) · [exact decimal calculator](https://agents.datenschaz.de/tools/dezimalrechner) · [JSON Schema validator](https://agents.datenschaz.de/tools/json-schema-validator)

## Legal

Operator: Datenschaz Deutschland UG (haftungsbeschränkt), Brunckstraße 10a, 67346 Speyer, Germany · [Imprint](https://agents.datenschaz.de/impressum) · [Terms (B2B)](https://agents.datenschaz.de/agb)

Code examples, `verifier/`, `test-vectors/` and `trust-anchors.datenschaz.json`: MIT License. `spec/`: CC BY 4.0. All other content, including this README, the icon and names: © Datenschaz Deutschland UG (haftungsbeschränkt), all rights reserved. Details in `LICENSE`.

## Restricted trial profile and operating models

The optional keyless endpoint `https://agents.datenschaz.de/_api/mcp?profile=trial` exposes seven tools only; no account, purchase or case creation operations. Existing quotas apply. See [operating models](betriebsmodelle.md), [guided start](start.md), [design concepts](produktwelten.md) and [local guide](local-sovereign.md). Design concepts are synthetic, not actual screenshots. Local Windows and real MCP client acceptance remain open.
