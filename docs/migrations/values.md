# Phase 7 shared values

The local 0.1.0 candidate defines 19 models and nine enums. Use the domain imports below for new code and declare a direct dependency on `swarmauri_values`. The old base modules re-export the same objects, including enum members. Code that persists qualified class names should account for the new defining module.

| Module under `swarmauri_values` | Definitions |
| --- | --- |
| `certs` | `EnrollmentStatus` |
| `crypto` | `AEADCiphertext`, `CryptoKeyRef`, `ExportPolicy`, `JWAAlg`, `KeyState`, `KeyType`, `KeyUse`, `WrappedKey` |
| `guardrails` | `AgentGuardrailContext`, `GuardrailContext`, `GuardrailResult`, `ModelGuardrailContext`, `ModelProviderGuardrailContext`, `PipelineGuardrailContext`, `ToolGuardrailContext`, `WorkflowGuardrailContext` |
| `key_providers` | `KeyAlg`, `KeyClass`, `KeySpec` |
| `provenance` | `Artifact`, `ProvenanceCapabilities`, `ProvenanceManifest`, `SignedArtifact`, `Status`, `VerificationPolicy`, `VerificationResult` |
| `signing` | `Signature` |

## Boundaries

* Layer 10 retains the existing core data contracts and specialized guardrail interfaces. Their nominal inheritance remains observable by consumers. The signing, crypto and key provider interfaces compose smaller capability ABCs. All 30 method parameter lists remain unchanged. C2PA requests only `IByteSigning`.
* Layer 15 depends directly on Pydantic and core. These data objects have no plugin identity, component registration, provider discovery or default provider selection.
* Layer 20 owns the component bases. Its legacy imports forward to layer 15. OpenBao and C2PA import values directly. Neither the values package nor the service requires the standard kernel.
* The standalone in-memory provider remains available. Its legacy counterpart in the standard kernel has separate implementation logic. Reconcile key handling and export behavior before retiring that path. This migration preserves the existing nominal contracts and does not convert them to structural protocols.

## Serialization

```python
from swarmauri_values.provenance import Artifact

image = Artifact(bytes([255, 0]), "image/png", "example.png")
assert Artifact.model_validate_json(image.model_dump_json()) == image
assert image.to_payload()["content"] == bytes([255, 0])
```

Artifact and signed evidence bytes use a tagged JSON object such as `{"base64":"/wA="}`. Consumers expecting a bare JSON string must adapt. Python payloads and the media passed to the signer retain raw bytes. This encoding is specific to these fields.

Use `CryptoKeyRef.public_payload()` for the restricted view. Treat `to_payload()` and full model dumps as sensitive because they can include key material. Never log those dumps or embed them in manifests.

## Verification

Run the values tests, base import identity tests and core capability tests in their own package environments. Run `scripts/verify_base_runtime.py` against installed wheels. The signing service's SDK-MIGRATION.md covers the private Docker rehearsal. A trusted result under a supplied pilot root establishes only local trust.

## Phase 8 expansion

The expanded local candidate has 190 top-level classes across 43 domain directories. The [assignment ledger](phase8.csv) records the old symbol, current implementation, recommended destination and observed runtime-check count from the audit. It tracks 308 assignments, including 136 pre-existing core contracts.

| Ownership decision | Rows |
| --- | ---: |
| Value with historical import alias | 147 |
| Value used by a registered compatibility adapter | 13 |
| Portable projection or approval settings split from a runtime binding | 5 |
| HTTP read protocols moved from base to core | 7 |
| Existing nominal core contracts retained | 135 |
| Existing structural core contract retained | 1 |

The adapter count includes both old base and variant paths pointing at the same value. The phase adds 162 distinct value classes. Preserve nominal checks for existing consumers. Carry forward the structural conversion proposals separately. Tests relying on subclass identity and validation of specific billing record and message types require a replacement check before changing those boundaries. PendingInteraction, Candidate, RepositorySnapshot and ServiceBinding remain shared in values so their historical imports can resolve without importing higher layers.

### Migration behavior

* Use the domain classes in `swarmauri_values.documents`, `vectors`, `messages` and `tools` for data exchange. The registered adapters retain component resources and discovery. The portable vector uses Python integers. Conversion to NumPy remains on the component adapter.
* Live inputs and events are data. The base imports still work, but registration and automatic service metadata are gone. Use the same tagged Base64 representation for binary stream chunks and signed media.
* Message construction and JSON validation no longer read files. For a deliberately selected file, the legacy HumanMessage adapter exposes `from_image_file(path)`. Portable callers can supply a data URL directly. Treat path selection as trusted application input.
* Experiment and benchmark runner bindings expose `portable()` without executable callbacks. Provider connections project just the endpoint and reject user information, query strings and fragments. Keep credentials out of endpoint paths. A score projection excludes its live program. Metadata and provider payloads still require application-specific filtering.
* DelegatedCredential.public_payload() omits the bearer token. The original full payload is sensitive. The delegation implementation remains responsible for tenant, revision, expiration and revocation checks.
* Import request and response contracts from `swarmauri_core.middlewares.http`. The ASGI dispatch implementation remains in base.

The SDK packages and signing service were verified as local candidates. Their existing production release pins are unchanged.
