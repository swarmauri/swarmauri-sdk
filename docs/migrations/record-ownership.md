# Record ownership in the local 0.12 candidate

Publication is on hold. The [dependency inventory](record-dependencies.csv) covers the 388 runtime declarations referencing the 34 distributions from #6537 at d60383d355. Changes to the impact reporting tooling through c968f320aa do not change those contracts.

## Family ownership

Reuse the core contracts and matching bases under `pkgs/10-interfaces/swarmauri_core/swarmauri_core` and `pkgs/20-bases/swarmauri_base/swarmauri_base`. The paths below name submodules of those roots. Default distributions live in `pkgs/30-standard-kernel`. They register constructors under the existing record entry points, never as alternative signing or encryption engines.

| Domain and representative interface / base | Neighboring implementation inspected | Decision |
| --- | --- | --- |
| crypto · ICryptoKeyRef / CryptoKeyRefBase | swarmauri_standard/key_providers/InMemoryKeyProvider.py constructs handles. OpenBaoSigner accepts them. | swarmauri_crypto_default provides seven portable key and ciphertext values. Keep key issuance and custody with their providers. |
| signing · ISignature / SignatureBase | 50-community/swarmauri_signing_openbao · OpenBaoSigner.sign_bytes and verify_bytes | swarmauri_signing_default provides three signature and intent values. Transit requests, pinned key versions and response processing stay with OpenBao. |
| provenance · IArtifact / ArtifactBase | 40-standards/swarmauri_provenance_c2pa · C2paProvenance.embed, extract and history | swarmauri_provenance_default provides six portable values. C2PA settings, trust processing and manifest encoding stay in the provider. |
| guardrails · IGuardrailResult / GuardrailResultBase | 40-standards/swarmauri_guard_default · Guard.result_factory and the existing Guardrail.evaluate implementation | Move swarmauri_guardrail_default to the kernel and extend it with eight contexts and results. Preserve the default allowlist policy and its separate entry point. This avoids a second default package and an upward dependency from kernel consumers. |

Use a clean environment. Mixing previous distributions and new defaults can register duplicate factories. Each constructor keeps its class name, fields, base, discovery group and facade resource. Replace each old distribution suffix `records_default` with `_default`. Callers of the interim standard modules should import directly from the corresponding family package.

```python
from swarmauri_core.provenance import IArtifact
from swarmauri_provenance_default import Artifact


def describe(value: IArtifact) -> str:
    return value.media_type


assert describe(Artifact(b"example", "text/plain", "test.txt")) == "text/plain"
```

## Dependency decisions

Classify the source by the strongest observed use of an imported name in Python code outside tests, examples, docs and scripts. Direct calls account for 204 declarations, other runtime references for 70, annotation-only uses for 17, and declarations without direct imports for 97. Static use cannot prove a dependency is redundant. Check factory lookups, model validation, registries and auxiliary files before dropping a requirement.

The four migrated distributions account for 115 declarations. Annotation-only users depend on core and keep concrete fixtures in development dependencies. Guarded tools require guardrail factories at runtime. The standard package remains a consumer for its own components. The service does not install it. No other users were identified in the local sibling repository scan. Private installations elsewhere remain unknown.

The remaining 273 declarations are deferred. Review model capabilities, model records, live configuration, tool steps and experiments next. Recompute the [candidate closure](sdk-0.12-packages.csv) after each change.

## Verification and release hold

Run each default package’s tests/unit/test_factory.py using the installed wheels. Together they verify all 24 original factory identities. Also test the facade registry and all nine affected demo locks. The private service stages the 12 local wheels and reuses locked typing. Its Docker build and candidate tests reject swarmauri_standard.

Keep all four previous record distribution names out of release workflows. No publisher or environment change is part of this migration. Reconcile names, registration, ownership and version availability separately before any release.
