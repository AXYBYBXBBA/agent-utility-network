<p align="center"><img src="icon.png" width="96" alt="Datenschaz Agent Utility Network icon"></p>

# Datenschaz Agent Utility Network

[![mcptry](https://mcptry.com/badge/app.floot.datenschaz-agents/agent-utility-network)](https://mcptry.com/servers/app.floot.datenschaz-agents/agent-utility-network)

**Verifiable utility tools for AI agents – every result comes with a signed, independently verifiable evidence package.**

Exact decimal math, SHA-256 hash verification, JSON Schema validation and citation source checks over REST, OpenAPI 3.1 and a remote MCP server. Built by [Datenschaz Deutschland UG (haftungsbeschränkt)](https://datenschaz.de).

- Website & docs: https://agents.datenschaz.de/docs
- MCP endpoint (Streamable HTTP): `https://agents.datenschaz.de/_api/mcp`
- OpenAPI 3.1: https://agents.datenschaz.de/openapi.json
- Machine-readable catalog: https://agents.datenschaz.de/_api/v1/catalog
- llms.txt: https://agents.datenschaz.de/llms.txt
- Official MCP Registry: `app.floot.datenschaz-agents/agent-utility-network`
- Free API key (200 trial credits, business customers): https://agents.datenschaz.de/konto

> This repository contains documentation, the registry entry, examples, **the open-source offline verifier, the format specification and the test vectors**. The hosted service itself is operated by Datenschaz Deutschland UG; its execution engine is not published here.

## Verify without trusting us

You do not need our verify endpoint to check our evidence:

- [`verifier/`](verifier): offline verifiers in **JavaScript and Python**. They are MIT-licensed and have no required dependencies.
- [`spec/aun-ep-0.1.md`](spec/aun-ep-0.1.md): the format and verification procedure (CC BY 4.0).
- [`spec/keys.md`](spec/keys.md): key fingerprints, rotation and revocation.
- [`test-vectors/`](test-vectors): 19 packages (valid, tampered, false success claim, invented citation, revoked key …) with their expected decisions. Both verifiers and the hosted endpoint pass all of them.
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
| `get_account_balance` | `GET /_api/v1/account` | Remaining credits | free |

1 credit = 0.001 € in the Starter pack. Prices incl. 19 % German VAT, business customers only.

## Connect via MCP

**Claude Code**

```bash
claude mcp add --transport http agent-utility-network https://agents.datenschaz.de/_api/mcp \
  --header "Authorization: Bearer YOUR_API_KEY"
```

**Claude Desktop / Cursor / VS Code / any MCP client** – see [`mcp.json`](mcp.json):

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

## Agent frameworks

These frameworks connect over MCP, with copy-paste setup in [integrations.md](https://agents.datenschaz.de/integrations.md):

- LangChain/LangGraph (`langchain-mcp-adapters`)
- OpenAI Agents SDK (`MCPServerStreamableHttp`)
- CrewAI (`MCPServerAdapter`)
- n8n (MCP Client Tool node)

## Share the proof

Every result carries three things:

- `evidence.share_url`: a public check page at `https://agents.datenschaz.de/v/<sha256>`, no account needed.
- `evidence.badge_url`: an SVG badge.
- `evidence.share_markdown`: the badge, linked to that page.

Put the link into reports, invoices and agent answers, so the recipient does not have to trust the agent.

## REST quickstart

```bash
curl -X POST https://agents.datenschaz.de/_api/v1/calc-decimal \
  -H "Authorization: Bearer $AUN_API_KEY" \
  -H "Idempotency-Key: invoice-2026-0001" \
  -H "Content-Type: application/json" \
  -d '{"input":{"op":"sum","values":["19.99","5.01","0.005"],"scale":2}}'
```

The response contains `evidence.package_sha256`. Fetch the package and verify it – no key needed:

```bash
curl "https://agents.datenschaz.de/_api/v1/evidence?sha256=PACKAGE_SHA256" -o package.json
curl -X POST https://agents.datenschaz.de/_api/v1/verify \
  -H "Content-Type: application/json" -d "{\"package\": $(cat package.json)}"
```

More: [`quickstart.py`](quickstart.py) (Python), [`quickstart.mjs`](quickstart.mjs) (Node.js).

## What the evidence proves – and what it does not

- A **signature** proves origin and integrity of the package, **not** that the result is correct for your purpose.
- A **hash match** proves byte identity, **not** authorship or truth.
- The executor's `SUCCESS` is **REPORTED** until the verifier independently recomputes it. Deterministic results (decimal math, hashing, citation checks) are recomputed; JSON Schema validation is currently reported as `Correctness=UNKNOWN` → `ESCALATED`.
- Unknown stays unknown. Details: https://agents.datenschaz.de/evidenz

## Privacy

Evidence packages contain the input and can be fetched by anyone who knows the package SHA-256. **Do not send personal or confidential data.** Privacy policy: https://agents.datenschaz.de/datenschutz

## Free browser tools

No key, nothing uploaded: [SHA-256 calculator](https://agents.datenschaz.de/tools/sha256-hash-berechnen) · [exact decimal calculator](https://agents.datenschaz.de/tools/dezimalrechner) · [JSON Schema validator](https://agents.datenschaz.de/tools/json-schema-validator)

## Legal

Operator: Datenschaz Deutschland UG (haftungsbeschränkt), Brunckstraße 10a, 67346 Speyer, Germany · [Imprint](https://agents.datenschaz.de/impressum) · [Terms (B2B)](https://agents.datenschaz.de/agb)

Code examples, `verifier/`, `test-vectors/` and `trust-anchors.datenschaz.json`: MIT License. `spec/`: CC BY 4.0. All other content, including this README, the icon and names: © Datenschaz Deutschland UG (haftungsbeschränkt), all rights reserved. Details in `LICENSE`.
