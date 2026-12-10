# AUN Local Sovereign Workbench + Agent Gateway

Distribution 0.7.1 EXPERIMENTAL (gateway runtime 0.6.0-experimental, unchanged). Separate local package, not the public cloud API. Contact deutschland@datenschaz.de for the experimental package or a scoped integration pilot. No production license, automatic payment or support SLA is offered here. Machine-readable integration status: https://agents.datenschaz.de/integrations.json.

## Local capabilities
HTML workbench and compact browser widgets: exact decimal sums, SHA-256 file checking, Ed25519 keys, encrypted key backup, proof verification, selected JSON evidence indexing, two manual folder snapshots, JSON formatting/basic checks and state comparison. Folder snapshots are not background monitoring; the inspector is not a full JSON Schema validator. Not native desktop windows.

Six experimental modules: Document Verify, Finance Verify, DevOps Evidence, Agent Governance, Workflow Evidence and Administration Evidence. See https://agents.datenschaz.de/local-products.json for 15 tools, seven startup profiles, limitations and the actual local inventory. The administration profile compares caller-supplied versioned checklists and reported document/receipt references; it does not determine legal completeness, deadlines, official delivery or administrative decisions. See https://agents.datenschaz.de/administration-use-cases.json and https://agents.datenschaz.de/verwaltung. No FIM/XÖV/FIT-Connect integration.

Optional local MCP stdio gateway (Node.js 22 recommended). No automatic file, shell or network access. No remote endpoint or automatic cloud upload. The calling host sees tool inputs and outputs and may transmit them to a model provider. Local execution is not local AI. Synthetic data only pending Windows/host acceptance, storage hardening and confidential-data approval. Full receipts may be plaintext; encrypted export is optional. No claim of independent certification.

Example compatible stdio client configuration (adapt the absolute path and merge into existing configuration; not an installation or client acceptance):
```json
{"mcpServers":{"aun-local":{"command":"node","args":["C:\\PATH\\local-gateway.mjs","--profile","administration"]}}}
```

Local Vault: manual AES-256-GCM encrypted JSON bundle of up to 100 records, integrity and duplicate checks, manual restore. Not an MCP tool or cloud endpoint. Local tests: 73/73 automated Linux/Node.js tests after extracting the ZIP; 68 file hashes checked. CHECK-WINDOWS.cmd is an offline acceptance helper, not a tested Windows installation. Actual Windows/browser and real MCP-host acceptance outstanding. Current status: https://agents.datenschaz.de/_api/v1/changelog.
