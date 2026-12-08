# AUN-EP/0.1 test vectors

- `vectors.json`:
  - 19 evidence packages, each with the trust anchors to use and the expected governance decision;
  - 6 canonicalisation cases;
  - the derivation of the test keys.
- `trust-anchors.test.json`: the default test anchors.

**The keys are derived from published seeds. Anyone can sign with them. Never trust them outside tests.**

An implementation conforms to [AUN-EP/0.1](https://agents.datenschaz.de/spec/aun-ep-0.1.md) when it reaches every expected decision and handles every canonicalisation case. The JavaScript and Python reference verifiers in [`../verifier`](../verifier) and the hosted verifier (`POST https://agents.datenschaz.de/_api/v1/verify` with caller-supplied anchors) all pass.

The test vectors are licensed under MIT.
