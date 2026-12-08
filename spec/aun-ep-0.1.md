# AUN-EP/0.1 – Evidence Package Format and Verification

**Status:** provisional, version 0.1, 8 December 2026
**Editor:** Datenschaz Deutschland UG (haftungsbeschränkt), Speyer, Germany
**Canonical URL:** https://agents.datenschaz.de/spec/aun-ep-0.1.md
**Licence of this text:** CC BY 4.0. The names Datenschaz, DBEO and EOM are not licensed with it.

This document specifies the evidence package that the Datenschaz Agent Utility Network returns with every paid call. It also specifies how anyone can check that package without asking or trusting the operator. It is a provisional adapter format. It is **not** the DBEO specification.

The key words MUST, MUST NOT, SHOULD and MAY are used as in RFC 2119.

---

## 1. What a package shows, and what it does not

A package that passes verification shows that:

- a task with fixed success criteria was signed by the orchestrator key, and the signature carries a time no later than the start of execution;
- the input, the output and the criteria are bound by SHA-256 and signed by the executor key, and nothing in them has changed since;
- for products with an independent implementation, a second, separate code path recomputed the result from the disclosed input and got the same value.

A package does **not** show that:

- the input was true, current or complete;
- the result is fit for any business purpose;
- the timestamps are correct. They come from the platform clock. No trusted timestamp authority is used.
- the operator is independent of the customer. Software cannot establish that.

A signature proves key possession and integrity. It does not prove factual correctness. The executor's `claimed_status` stays **REPORTED** until a verifier recomputes it. Anything that cannot be checked stays **UNKNOWN**. Missing is not zero.

## 2. Roles

| Role | What it does |
|---|---|
| Orchestrator | Declares the task and its success criteria and signs them **before** execution. |
| Executor | Runs the deterministic product code and signs the whole package after execution. |
| Verifier | Checks a package against trust anchors that **it** chooses. Needs no network access. |
| Trust anchor | A public key, its role and its status, accepted by the verifier (section 6). |

## 3. Canonical JSON

All hashes and signatures are computed over canonical JSON text, encoded as UTF-8.

1. Objects: members sorted by key, comparing keys as sequences of UTF-16 code units (the default JavaScript sort). No whitespace. Members whose value is undefined are omitted.
2. Arrays: elements in order, separated by `,`.
3. Strings: serialised exactly as ECMAScript `JSON.stringify` does. That means escaping `"` and `\`; writing `\b \f \n \r \t` for those characters; writing `\u00XX` with lowercase hex for other code points below U+0020; and escaping lone surrogates as `\uDXXX`. Every other character is written literally, including U+007F and non-ASCII.
4. Numbers: only integers in the range ±(2^53 − 1), written in shortest decimal form (`-0` becomes `0`; an integer-valued number such as `1.0` becomes `1`). Any other number MUST be rejected. Decimal values are carried as strings.
5. `true`, `false` and `null` are literal.

`sha256(x)` means the lowercase hex SHA-256 of the UTF-8 bytes of `canonical(x)`.

The test vectors (section 9) contain canonicalisation cases, including the UTF-16 key order.

## 4. Package structure

```
{
  "format": "AUN-EP/0.1-provisional",
  "format_note": string,
  "publisher": string,
  "task": {
    "task_id", "product_id", "product_version",
    "input_sha256":    sha256(input),
    "success_criteria": [ criterion, ... ],
    "criteria_sha256": sha256(success_criteria),
    "declared_at":     ISO 8601 UTC timestamp,
    "authorization":   { "customer_ref", "billing", "credits" }
  },
  "task_signature":     signature over canonical(task) by an orchestrator key,
  "disclosure":         "FULL_INPUT" | other value,
  "input":              the input (present when disclosure is FULL_INPUT),
  "execution": {
    "executor_id", "started_at", "finished_at", "duration_us", "runtime",
    "output", "output_sha256": sha256(output) or null,
    "error": string or null,
    "claimed_status": "SUCCESS" | "FAILED"
  },
  "claims":      [ { "claim", "status": "OBSERVED" | "REPORTED", "by", "note"? } ],
  "lifecycle":   { "AUTHORIZED", "EXECUTED", "VERIFIED", "APPROVED" },
  "uncertainty": [ string, ... ],
  "cost":        { "model_tokens", "credits_charged", "infra_cost" },
  "executor_signature": signature over canonical(package without executor_signature)
}
```

The required sections are `format`, `task`, `task_signature`, `execution`, `claims` and `uncertainty`. The package SHA-256 is `sha256(package)`, including `executor_signature`. That value addresses the package at `GET /_api/v1/evidence?sha256=…`.

**Success criteria** have an `id`, a `type` and a `description`:

- `required_fields` with `fields: [names]`: each name MUST be a key of `execution.output`.
- `recompute_equal` with `field: name`: an independent recomputation from the disclosed input MUST give a value whose canonical form equals the canonical form of `execution.output[name]`.

## 5. Signatures

```
{ "alg": "Ed25519", "key_id": "<role>:<id>", "sig": base64url(signature), no padding }
```

- The algorithm is pure Ed25519 (RFC 8032) over the UTF-8 bytes of the canonical JSON of the signed object.
- `task_signature` signs `task`.
- `executor_signature` signs the package object with the `executor_signature` member removed.
- `key_id` is the role, a colon, and the first 16 characters of the base64url form of the raw 32-byte public key. It is an identifier, not a fingerprint. Verifiers MUST look keys up in their trust anchors and MUST NOT derive trust from the `key_id` alone.

## 6. Trust anchors and key status

A trust-anchor document is either a JSON array or an object with an `anchors` array. Each anchor has:

| Field | Required | Meaning |
|---|---|---|
| `key_id` | yes | as in section 5 |
| `role` | yes | `orchestrator` or `executor` |
| `public_key_pem` | yes | SPKI PEM of the Ed25519 public key |
| `alg` | no | `Ed25519` |
| `status` | no | `active` (default), `retired` or `revoked` |
| `valid_from`, `valid_until` | no | ISO 8601. If present, the signing time MUST lie inside the window. |
| `revoked_at` | no | informational |

A signature is accepted only if all of the following hold:

- its `key_id` is among the anchors;
- the anchor's role matches the signature's role;
- the status is not `revoked`;
- any validity window contains the signing time. The signing time is `task.declared_at` for the task signature and `execution.finished_at` for the executor signature.

A revoked key fails **regardless of the signing time**, because a compromised key can produce any timestamp. The rotation and revocation procedure is in [keys.md](https://agents.datenschaz.de/spec/keys.md).

The verifier, not the package, decides which anchors to trust. Datenschaz publishes its own anchors at `/_api/v1/trust-anchors`, with a pinned copy in the open-source repository.

## 7. Verification procedure

A verifier reports each dimension separately as PASS, FAIL or UNKNOWN, with a detail. There is no aggregate score.

1. **Completeness:** all required sections are present. If not, FAIL and stop. Only governance (section 8) is evaluated after that.
2. **Authenticity:** both signatures are valid under section 6.
3. **Integrity:**
   - `sha256(task.success_criteria)` equals `task.criteria_sha256`;
   - if `output` is not null, `sha256(output)` equals `output_sha256`;
   - if `disclosure` is `FULL_INPUT`, `sha256(input)` equals `task.input_sha256`;
   - a value that cannot be canonicalised is a FAIL.
4. **TemporalBinding:** `declared_at` ≤ `started_at` and the task signature is valid. Unparseable timestamps are a FAIL. Passing means "fixed before execution according to the platform clock", nothing stronger.
5. **Execution:** FAIL if `execution.error` is set. The detail repeats `claimed_status` as REPORTED.
6. **Correctness:** each criterion is evaluated (section 4).
   - If the input is not disclosed, or the verifier has no independent implementation for the product, `recompute_equal` is UNKNOWN.
   - Correctness is FAIL if any criterion fails, UNKNOWN if any is unknown or none exist, and PASS otherwise.
7. **Independence:** always UNKNOWN in this version.

**Independent recomputation** is defined for:

| Product | Recomputed fields | Rule |
|---|---|---|
| `calc.decimal` | `result` | exact sum or product of decimal strings, rounded half-even to `scale` |
| `hash.sha256.verify` | `computed_sha256`, `match` | SHA-256 of the content decoded as utf8 or base64, compared with `expected_sha256` |
| `claim.source.check` | `results`, `sources` | per claim: NO_SOURCE, UNKNOWN_SOURCE_ID, NO_QUOTE, QUOTE_FOUND or QUOTE_NOT_FOUND (see below) |
| `json.schema.validate` | — | no independent implementation yet: stays UNKNOWN |

Details for `claim.source.check`:

- With `match: "whitespace"`, source and quote are NFC-normalised, runs of ECMAScript whitespace are collapsed to one space, and the ends are trimmed.
- The search is non-overlapping and finds at most 1000 occurrences.
- Offsets and lengths are in UTF-16 code units.
- `quote_sha256`, `sha256` and `normalized_sha256` are plain SHA-256 values over UTF-8 bytes, not over canonical JSON.

## 8. Governance policy `accept-deterministic-v1`

Governance is a separate decision from verification.

- **REJECTED** if any of Completeness, Authenticity, Integrity, TemporalBinding or Correctness is FAIL.
- Otherwise **ESCALATED** if any of them is not PASS.
- Otherwise **ACCEPTED**.

If `claimed_status` is SUCCESS and Correctness is FAIL, the first reason MUST be `FALSE_SUCCESS_CLAIM_DETECTED`. This is the case where an executor signs a wrong result.

ACCEPTED means the package is internally consistent and independently recomputed under this policy. It is not approval of a business outcome.

## 9. Conformance and test vectors

An implementation conforms to this version if it reaches the expected decision for every package vector and handles every canonicalisation vector in [test-vectors/vectors.json](https://github.com/AXYBYBXBBA/agent-utility-network/tree/main/test-vectors). The vectors are signed with **test keys derived from published seeds**. Anyone can sign with them, and they MUST NOT be trusted outside tests.

The vectors cover:

- valid packages for each product, including Unicode, non-BMP characters and NFC cases;
- the json-schema escalation, and input that was not disclosed;
- a false success claim and an invented quote marked as found;
- tampering after signing, a swapped input and weakened criteria;
- an unknown key, a swapped role and criteria declared after execution started;
- a missing section;
- a revoked key, and a retired key inside and outside its validity window.

Reference implementations (MIT licence, zero required dependencies):

- JavaScript (Node.js ≥ 18): `verifier/js`
- Python (≥ 3.9): `verifier/python`, which uses `cryptography` when installed and otherwise a pure RFC 8032 fallback

Both reach identical reports on all vectors. The production verifier (`POST /_api/v1/verify`) is tested against the same vectors.

## 10. Security considerations

- **Clock:** the timestamps are self-asserted. An operator with access to its own signing keys could backdate. A trusted timestamp authority (RFC 3161 or an eIDAS-qualified timestamp) is planned and not yet implemented.
- **Key custody:** the signing keys are software keys in the hosting provider's private storage. They are not in a hardware security module.
- **Same organisation:** the production verifier is a separate code path written by the same organisation. Running one of the open-source verifiers yourself removes the dependence on the operator's verification, but it does not make the original execution independent.
- **Disclosure:** a package with `FULL_INPUT` contains the input. Anyone who knows the package SHA-256 can download it. Do not send secrets.
- **Replay is not re-execution:** recomputing a deterministic result from the disclosed input is evidence about that result, not a new execution of the original call.
- **Model output is not evidence:** none of the products uses a language model. A package never certifies the content of model output, only what the deterministic check states.

## 11. Changes

- 0.1 (2026-12-08): first published version. Adds optional key status and validity windows to trust anchors. These are backwards compatible: an anchor without them is treated as active.
