# Migrating key, signing and transport records

Use the interfaces below for annotations and the corresponding kernel package for construction. Declare the top-level distribution you import. The crypto and signing constructors both ship in `swarmauri_standard`. The old concrete imports from `swarmauri_core` have been removed.

| Contracts | Constructors | Import from |
| --- | --- | --- |
| `swarmauri_core.crypto` | `KeySummary`, `KeyVersionInfo`, `KeyDescriptor`, `KeySummaryPage`, `CryptoKeyRef`, `AEADCiphertext`, `WrappedKey` | `swarmauri_standard.records.crypto` |
| `swarmauri_core.key_providers` | `KeySpec` | `swarmauri_keyspec_default` |
| `swarmauri_core.signing` | `Signature`, `SignIntent`, `VerifyIntent` | `swarmauri_standard.records.signing` |
| `swarmauri_core.transports` | `TransportCapabilities` | `swarmauri_transportcapabilities_default` |

Prefix each constructor name with `I` for its contract. The crypto inventory `Page` becomes `KeySummaryPage` and crypto `KeyRef` becomes `CryptoKeyRef`. The separate cipher-suite `KeyRef` stays unchanged. Replace `Ciphertext` and `WrapResult` with `AEADCiphertext` and `WrappedKey`.

```python
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_standard.records.crypto import CryptoKeyRef

key: ICryptoKeyRef = CryptoKeyRef(
    "demo", 1, KeyType.OPAQUE, (KeyUse.SIGN,), ExportPolicy.NONE
)
assert key.key_type == KeyType.OPAQUE
assert key.to_payload()["type"] == key.key_type
assert CryptoKeyRef(**key.to_payload()) == key
```

On key references, summaries and descriptors, read the key kind from `key_type`. The SDK uses `type` as the component discriminator. The constructor still accepts the legacy payload field `type`.

Use `record.revised(**changes)` for immutable updates and `record.to_payload()` for domain fields without component metadata. Payloads can contain key material. Keep them out of logs. Signatures still support mapping access, including `signature["sig"]`.
