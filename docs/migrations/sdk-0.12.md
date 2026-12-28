# SDK 0.12 migration

This change moves core, base, standard and the facade to 0.12.0 together. Use a clean environment for the upgrade. A resolver can accept older packages with loose lower bounds even when they import concrete types removed from core. In particular, do not combine the 0.1.0 OpenBao signer with core 0.12.

## Runtime contracts

| 0.11 usage | 0.12 replacement |
| --- | --- |
| `swarmauri_core.crypto.types.KeyRef` | Accept `swarmauri_core.crypto.ICryptoKeyRef` and construct `swarmauri_crypto_default.CryptoKeyRef` |
| `key.type` for the key algorithm | Read `key.key_type`. The component discriminator is `type` |
| `ExportPolicy`, `KeyType`, `KeyUse` in core | Import from `swarmauri_base.crypto.enums` |
| `swarmauri_core.signing.Signature` | Accept `swarmauri_core.signing.ISignature` and construct `swarmauri_signing_default.Signature` |
| Concrete artifact and verification policy in core | Import `Artifact` and `VerificationPolicy` from `swarmauri_provenance_default` |
| `dataclasses.replace(artifact, content=data)` | Use `artifact.revised(content=data)` for a validated copy |

The 0.2.0 OpenBao signer accepts an EC signing handle with the configured key name and version, `ExportPolicy.NONE`, and no private material. It rejects incompatible handles before calling Transit. The server operator must separately enforce non-exportability and restrict the authenticated client. See the [signer example](../../pkgs/50-community/swarmauri_signing_openbao/README.md).

The distance aliases scheduled for removal at 0.12 are archived under `pkgs/999_deprecated_dead` with their original 0.11 constraints and replacement guides. Use the corresponding metric, pseudometric or similarity contract. The retired `IDistanceSimilarity`, `DistanceBase` and `VisionDistanceBase` imports are no longer available.

## Package audit and release hold

The [dependency table](sdk-0.12-packages.csv) lists 42 packages in dependency order, with 40 candidate builds and two existing versions. This is an inventory only. See [record ownership](record-ownership.md) before considering release. The private pilot uses the 13 marked rows. It builds 12 local wheels without swarmauri_standard and retains the locked typing wheel. The default facade uses core and base. Install `swarmauri[standard]` for components still in the legacy package. Vault Transit still brings standard into the wider certificate candidate list. Document and vector defaults need 0.1.1 for base 0.12 compatibility.

Recompute the full dependency closure after each ownership change. Assign fresh versions to additional changed consumers before any release. Never replace an existing PyPI artifact.

## Validation

From `pkgs/`, run `uv lock --python 3.12`, then `uv run --package swarmauri_signing_openbao --directory 50-community/swarmauri_signing_openbao pytest`. Build each row marked `build` with `uv build --package NAME --wheel --out-dir DEST`. Install all candidate wheels together in a fresh environment and run `uv pip check`. Use the private service's `stage_sdk.py` to test the smaller service closure against the existing hash-locked third-party dependencies. An isolated pilot signature demonstrates integrity and explicit test-root trust only.
