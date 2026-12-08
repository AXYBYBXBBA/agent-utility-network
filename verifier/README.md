# aun-verify – offline verifier for AUN-EP evidence packages

Check an evidence package from the [Datenschaz Agent Utility Network](https://agents.datenschaz.de) **on your own machine**, without network access and without trusting the operator or the agent that made the call.

- **JavaScript** (Node.js ≥ 18): [`js/`](js), no dependencies
- **Python** (≥ 3.9): [`python/`](python), no required dependencies. It uses `cryptography` when installed and a pure RFC 8032 Ed25519 fallback otherwise.
- **Specification:** [AUN-EP/0.1](https://agents.datenschaz.de/spec/aun-ep-0.1.md) · **Key policy:** [keys.md](https://agents.datenschaz.de/spec/keys.md)
- **Test vectors:** [`../test-vectors`](../test-vectors). Both implementations produce identical reports on all of them, and so does the hosted verifier.

## What it checks

Each dimension is reported separately as PASS, FAIL or UNKNOWN:

- **Completeness:** all required sections are present.
- **Authenticity:** both Ed25519 signatures are valid, with the right role and key status.
- **Integrity:** the criteria, input and output hashes match.
- **TemporalBinding:** the success criteria were signed before execution started (platform clock).
- **Execution:** the executor's reported status.
- **Correctness:** the result is **independently recomputed** from the disclosed input (decimal math, SHA-256, citation checks).
- **Independence:** always UNKNOWN; software cannot establish who runs it.

The governance decision (`accept-deterministic-v1`) is ACCEPTED, REJECTED or ESCALATED. An executor that signs a wrong result is caught as `FALSE_SUCCESS_CLAIM_DETECTED`.

A signature proves key possession and integrity, not factual correctness. Unknown stays UNKNOWN.

## Use

1. Get a package, for example with `GET https://agents.datenschaz.de/_api/v1/evidence?sha256=…`.
2. Decide which keys you trust. The Datenschaz keys are at `/_api/v1/trust-anchors`, with a pinned copy in [`../trust-anchors.datenschaz.json`](../trust-anchors.datenschaz.json). Compare both.
3. Verify offline:

```bash
# Node.js
node js/bin/aun-verify.mjs package.json --anchors ../trust-anchors.datenschaz.json

# Python
cd python && python -m aun_verify package.json --anchors ../../trust-anchors.datenschaz.json
```

The exit code is `0` for ACCEPTED, `1` for REJECTED, `2` for ESCALATED and `3` for an input error. Add `--json` for the full report.

As a library:

```js
import { verifyPackage, anchorsFrom } from "./js/src/index.mjs";
const report = verifyPackage(pkg, anchorsFrom(trustAnchorDoc));
```

```python
from aun_verify import verify_package, anchors_from
report = verify_package(pkg, anchors_from(trust_anchor_doc))
```

## Run the tests

```bash
node js/test/run-vectors.mjs
python python/tests/test_vectors.py
```

## Licence

MIT. See [LICENSE](LICENSE). The names Datenschaz, DBEO and EOM are not licensed.
