# Key policy – Datenschaz Agent Utility Network

**Version:** 0.1, 8 December 2026
**Applies to:** the Ed25519 keys published at https://agents.datenschaz.de/_api/v1/trust-anchors
**Format:** [AUN-EP/0.1, section 6](https://agents.datenschaz.de/spec/aun-ep-0.1.md)

## Current keys

| key_id | role | SHA-256 of the SPKI public key (DER) | status |
|---|---|---|---|
| `orchestrator:rp7MMt4eJZnFvCnO` | orchestrator | `f3026d7ae89dfdf498ae4728987160965512dcd5d8d077660bd44bae1cf27d61` | active |
| `executor:BLHYaLvNU6_s8-mY` | executor | `e102b8fd6b22fe9bd98f5908a51e01e1b603840746a50970d287fc5f375bd3af` | active |

Check the keys through two channels before you trust them:

1. the live endpoint;
2. the pinned copy `trust-anchors.datenschaz.json` in the open-source repository.

The fingerprints must match. If they differ, trust neither and write to deutschland@datenschaz.de.

## Custody

The keys are software keys, generated on the server, stored in the hosting provider's private storage and never returned by any endpoint. There is no hardware security module. Datenschaz states this openly because it limits how much a signature can carry.

## Planned rotation

1. A new key is generated and published with `status: "active"` and `valid_from`.
2. At least **30 days** before the old key stops signing, the rotation is announced on the trust-anchor endpoint and in the repository.
3. The old key gets `status: "retired"` and `valid_until`. Packages it signed inside that window keep verifying. Packages that claim a later signing time fail.
4. Retired keys stay in the anchor list. They are never deleted, so old packages remain verifiable.

## Compromise

If a key is suspected to be compromised:

1. It is immediately set to `status: "revoked"` with `revoked_at`.
2. A replacement key is published.
3. The incident and its affected period are described in the repository.

A revoked key fails **for every package, including older ones**. A compromised key can sign any timestamp, so signing time cannot separate genuine from forged packages. Customers who need old evidence after a revocation can have the deterministic results recomputed and re-signed under the new key. The new package references the old package SHA-256.

## Your own anchors

The verifier decides which keys to trust, not the package. You may keep your own anchor file, add keys of other verification bodies once they exist, and remove keys you no longer trust. Both open-source verifiers and `POST /_api/v1/verify` accept caller-supplied anchors.

## Outlook (not implemented)

- Countersignatures by independent verification bodies with their own keys and a `verifier` role.
- A trusted timestamp (RFC 3161 or an eIDAS-qualified timestamp) in place of the platform clock.
- Keys held in a hardware security module.

These are plans, not current properties.
