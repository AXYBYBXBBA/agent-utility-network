# Datenschaz Agent Utility Network — release history

Canonical machine-readable source: https://agents.datenschaz.de/_api/v1/changelog. MCP: get_release_feed with no arguments, or resources/read for the same URL. Free; no key on the public endpoint. Publisher release information, not an independently signed attestation.

## Public 1.2.6 — 2026-12-12
- Privacy Capture 0.1.1 browser preview: local opaque PNG redaction, optional native text detection where available and mandatory visual review. No remote image processing or signed receipt.
- Release-scoped aggregate tool-call counters from introduction of the new measurement; no retrospective attribution.
- Remote tool inventory, prices, quotas and authorization unchanged. The separate experimental Windows prototype and external registry publication are not part of this deployment.

## Public 1.2.5 — 2026-12-12
- Public MCP discovery returns only keyless tools. Authenticated discovery is scoped by key role and mode; reconnect or refresh tools/list after changing credentials.
- Public schemas, examples and integration descriptions aligned. Anonymous idempotency requests fail explicitly rather than silently losing the requested guarantee. Invalid authenticated MCP idempotency values are rejected.
- Prices, quotas, evidence format, execution authorization and data restrictions unchanged. External registry publication is separate.

## Public 1.2.4 — 2026-12-10
- Optional unsigned MCP result metadata, separately readable error context, JSON-RPC error data and REST product response header. Existing structured results, REST bodies and signed packages unchanged.
- Public response-context descriptor and JSON Schema, discoverable through MCP resources and the release catalog.
- Owner UTC daily counts; restricted trial, malformed call, role and case/checkout rate-limit denials counted prospectively. No historical reconstruction.

## Public 1.2.3 — 2026-12-10
- Optional restricted keyless MCP profile with seven free tools. No paid calls, account operations or case creation in this profile. Shared existing quotas and standard MCP unchanged.
- Dashboard version marker and trial discovery in catalog.
- Operating model overview, four Markdown discovery pages and updated local distribution discovery.

## Public 1.2.2 — 2026-12-10
- Website-only design gallery update: six clearly labeled synthetic product concepts; no change to MCP/API runtime version.
- Keyless synthetic calculation and verification demo, guided onboarding and structured error recovery.
- Aggregate registration events and separate internal/test accounts; no individual visitor identifiers or database schema migration.
- Existing tools, pricing and access rules unchanged. External registry publication separate.

## Public 1.2.1 — 2026-12-09
- New integration status JSON and MCP resource: 33 integration routes, distinguish templates, tested local cores and planned integrations.
- Corrected local distribution metadata (0.6.1, runtime 0.6.0 unchanged); registry descriptor provided separately from official registry publication.
- Documented external API case endpoint and removed unused development payment helper. Existing scoped API authentication and prices unchanged.

## Public 1.2.0 — 2026-12-09
- New REST/MCP release discovery and profile boundaries.
- Machine-readable catalog, OpenAPI and server card aligned with the running tool inventory, scoped keys, private cases, pricing and replay/retention limits.
- Local product discovery and administrative use-case resources added. Local tools are not executable on the public server.
- No change to existing credit pricing, evidence format or confidential processing permissions.

## Public 1.1.0 — 2026-12-09
- Restricted customer database connection; 9 RLS tables, 21 policies.
- Scoped live API keys: admin/member/agent. Test keys execution-only.
- New cases private by default; historical visibility retained.
- Atomic metered executions, replay guard and signed case verification.
- Synthetic API acceptance and migration passed; no blanket confidential-data release.

## Local Sovereign 0.7.1 — experimental acceptance patch
- Corrected test metadata; local offline integrity/regression runner. 73 tests and 68 file hashes verified from extracted ZIP. Gateway runtime unchanged; actual Windows acceptance open.

## Local Sovereign 0.7 — experimental
- Local Vault: explicit encrypted multi-record bundle export and restore. Not a cloud or MCP tool. No confidential processing approval.

## Local Sovereign 0.6.1 — experimental distribution patch
- Integration inventory corrected to 15 tools and seven startup profiles; 68 regression tests repeated. Runtime remains 0.6.0-experimental. No external host acceptance or confidential-data release.

## Local Sovereign 0.6 — experimental
- Administration Evidence: versioned caller-supplied checklist preflight and receipt reference comparison; 15 local tools, seven profiles, six modules. 68 automated Linux/Node.js tests passed; Windows and real MCP-host acceptance open.
- [Product inventory](/local-products.json) · [Administration use cases](/administration-use-cases.json). No official integration or legal completeness/receipt validation.

## Local Sovereign 0.5 — experimental
- Five product modules, enforced startup tool profiles, recomputable product receipts, minimal signature proof and encrypted export.

## Local Sovereign 0.4 — experimental
- CSV reconciliation, integration center and configuration templates.

## Local Sovereign 0.3 — experimental
- Workbench, compact browser widgets, six local stdio MCP tools, evidence explorer, manual folder snapshots, JSON inspector and state comparison.
- Automated package tests: 28 passed (Linux/Node.js; synthetic DOM and real stdio subprocess). Windows/real MCP host acceptance outstanding.
- Not hosted as a remote service. No confidential data approval, no licensed production distribution. [Guide](/local-sovereign.md).

## Business Private
BLOCKED for confidential payloads. Scope gate prototype tested in isolation; contract, transfer, security and integration gates outstanding. No production activation.