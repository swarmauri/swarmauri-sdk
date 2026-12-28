# Migrating enums, flags and errors

Add a direct dependency on `swarmauri_base` wherever you use these runtime types. Import interfaces from `swarmauri_core` as before. The former runtime exports have been removed, including re-exports from the key, transport, and proof-of-possession packages.

| Former module | New module | Names |
| --- | --- | --- |
| `swarmauri_core.axioms` | `swarmauri_base.axioms.enums` | `Property` |
| `swarmauri_core.crypto.types` | `swarmauri_base.crypto.enums` | `JWAAlg`, `KeyType`, `KeyUse`, `KeyState`, `ExportPolicy` |
| `swarmauri_core.crypto.types` | `swarmauri_base.crypto.errors` | `KmsError`, `NotFound`, `Disabled`, `PermissionDenied`, `UnsupportedAlgorithm`, `InvalidState`, `IntegrityError` |
| `swarmauri_core.delegation.models` | `swarmauri_base.delegation.errors` | `GrantConflictError` |
| `swarmauri_core.evaluators.IEvaluate` | `swarmauri_base.evaluators.errors` | `EvaluationError` |
| `swarmauri_core.key_providers.types` | `swarmauri_base.key_providers.enums` | `KeyClass`, `KeyAlg` |
| `swarmauri_core.mre_crypto.types` | `swarmauri_base.mre_crypto.enums` | `MreMode` |
| `swarmauri_core.pipelines.IPipeline` | `swarmauri_base.pipelines.enums` | `PipelineStatus` |
| `swarmauri_core.pop.ipop` | `swarmauri_base.pop.errors` | `PoPError`, `PoPParseError`, `PoPBindingError`, `PoPVerificationError` |
| `swarmauri_core.pop.types` | `swarmauri_base.pop.enums` | `PoPKind`, `BindType`, `Feature` |
| `swarmauri_core.run_stores.errors` | `swarmauri_base.run_stores.errors` | `RunConflictError` |
| `swarmauri_core.tasks.models` | `swarmauri_base.tasks.errors` | `TaskConflictError` |
| `swarmauri_core.transports.enums` | `swarmauri_base.transports.enums` | `Protocol`, `IOModel`, `Cast`, `Feature`, `SecurityMode`, `AddressScheme` |
| `swarmauri_core.transports.http_errors` | `swarmauri_base.transports.http_errors` | `HttpTransportError`, `HttpRequestError`, `HttpStatusError` |

## Choosing imports

The key provider and crypto vocabulary have distinct owners. In particular, `swarmauri_core.keys` still exports `IKeyProvider`, `ICryptoKeyRef` and `IKeySpec`.

```python
from swarmauri_base.crypto.enums import ExportPolicy, KeyUse
from swarmauri_base.key_providers.enums import KeyAlg, KeyClass
from swarmauri_core.key_providers import IKeySpec
from swarmauri_base.key_providers import KeySpec

spec: IKeySpec = KeySpec(
    KeyClass.asymmetric, KeyAlg.ED25519, (KeyUse.SIGN,), ExportPolicy.PUBLIC_ONLY
)
assert spec.alg.value == "ED25519"
```

Core uses structural types for enum names and values. Keep using the concrete enums for construction, membership checks and serialization. Mathematical obligation sets in core now contain string values. To recover an enum member from an obligation, use `Property(value)` from `swarmauri_base.axioms.enums`.

## Flags and exceptions

```python
from swarmauri_base.pop.enums import Feature as ProofFeature
from swarmauri_base.transports.enums import Feature as TransportFeature
from swarmauri_base.transports.http_errors import HttpStatusError, HttpTransportError

features = ProofFeature.REPLAY | ProofFeature.ATH
assert features.value == 6
assert TransportFeature.RELIABLE.name == "RELIABLE"
assert issubclass(HttpStatusError, HttpTransportError)
```

The two feature types are independent. Only proof-of-possession features support flag combinations. Catch exceptions from their new modules. HTTP status errors retain their original response object and status code.

Existing wire values are unchanged. Update stored Python import paths separately if a configuration or serialized Python object refers to the former module names.
