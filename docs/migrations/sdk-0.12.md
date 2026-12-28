# SDK 0.12 migration

This change moves core, base, standard and the facade to 0.12.0 together. Use a clean environment for the upgrade. A resolver can accept older packages with loose lower bounds even when they import concrete types removed from core. In particular, do not combine the 0.1.0 OpenBao signer with core 0.12.

## Runtime contracts

| 0.11 usage | 0.12 replacement |
| --- | --- |
| `swarmauri_core.crypto.types.KeyRef` | Accept `swarmauri_core.crypto.ICryptoKeyRef` and construct `swarmauri_cryptorecords_default.CryptoKeyRef` |
| `key.type` for the key algorithm | Read `key.key_type`. The component discriminator is `type` |
| `ExportPolicy`, `KeyType`, `KeyUse` in core | Import from `swarmauri_base.crypto.enums` |
| `swarmauri_core.signing.Signature` | Accept `swarmauri_core.signing.ISignature` and construct `swarmauri_signingrecords_default.Signature` |
| Concrete artifact and verification policy in core | Import `Artifact` and `VerificationPolicy` from `swarmauri_provenancerecords_default` |
| `dataclasses.replace(artifact, content=data)` | Use `artifact.revised(content=data)` for a validated copy |

The 0.2.0 OpenBao signer accepts an EC signing handle with the configured key name and version, `ExportPolicy.NONE`, and no private material. It rejects incompatible handles before calling Transit. The server operator must separately enforce non-exportability and restrict the authenticated client. See the [signer example](../../pkgs/50-community/swarmauri_signing_openbao/README.md).

The distance aliases scheduled for removal at 0.12 are archived under `pkgs/999_deprecated_dead` with their original 0.11 constraints and replacement guides. Use the corresponding metric, pseudometric or similarity contract. The retired `IDistanceSimilarity`, `DistanceBase` and `VisionDistanceBase` imports are no longer available.

## Package audit and release order

The [dependency table](sdk-0.12-packages.csv) covers the default runtime closure of the facade, certificate adapters, provenance providers, content tools and OpenBao pilot. Install lower order numbers first. The 45 members include 43 candidate builds and two unchanged dependencies. The service column selects its 13 packages. It reuses typing 0.11.3 and builds the other twelve. Default record distributions must be available before their consumers. The facade also needs experiment records. The PyPI document and vector defaults at 0.1.0 cap base below 0.12, so standard requires 0.1.1 of both.

The workspace has 853 members after removing 13 obsolete members. The audit checked 2,404 internal runtime edges plus 87 from eight standalone demos with direct constraint changes. A ninth demo, the Groq skill agent, needs its lock refreshed for transitive dependencies. It also checked 358 dependency-group and 149 optional requirements against the local versions. Extras and test dependencies do not determine the runtime order. The remaining 798 workspace consumers with updated constraints retain their own release versions. Before publishing any of those, assign a fresh version and include its full runtime dependency closure. Never rebuild an existing PyPI version in place.

## Validation

From `pkgs/`, run `uv lock --python 3.12`, then `uv run --package swarmauri_signing_openbao --directory 50-community/swarmauri_signing_openbao pytest`. Build each row marked `build` with `uv build --package NAME --wheel --out-dir DEST`. Install all candidate wheels together in a fresh environment and run `uv pip check`. Use the private service's `stage_sdk.py` to test the smaller service closure against the existing hash-locked third-party dependencies. An isolated pilot signature demonstrates integrity and explicit test-root trust only.
