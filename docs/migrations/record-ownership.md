# Record ownership in the local 0.12 candidate

Publication is on hold. The [dependency inventory](record-dependencies.csv) covers the 388 runtime declarations referencing the 34 distributions from #6537 at d60383d355. Changes to the impact reporting tooling through c968f320aa do not change those contracts.

## Phase 2 snapshot before the variant rule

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

## Phase 3 · Shared values and interchangeable variants

A `swarmauri-<family>-<variant>` distribution implements the family contract through the family base. Another variant can replace it at the same call site. A request, result or configuration used by multiple implementations belongs in the existing base family module. The shared value keeps its own typed contract, validation and serialized identity. It does not constitute a variant of the component consuming it.

This phase retires six distributions and resolves another 66 declarations. The remaining 207 declarations are deferred. Revisit the phase 2 value packages under this rule separately. The [candidate closure](sdk-0.12-packages.csv) is an inventory and carries no publishing authorization.

| Family module under swarmauri_base | Shared constructors | Implementations and responsibility |
| --- | --- | --- |
| models | ModelCapabilities, GenerationRequest, GenerationResult, EmbeddingRequest, EmbeddingResult | SimulatedModel and ReplayModel derive from TextGenerationModelBase. Each chooses how to encode and complete the same request. |
| live_models | LiveCapabilities, LiveConfig | The OpenAI, Gemini and other live providers own session negotiation and transport behavior. LiveCapabilitiesBase retains model capability behavior. |
| tool_llms | ProposedToolCall, ToolStep, ToolStepResult | OpenAI and Gemini produce correlated calls. The agent runner consumes them. The existing ToolLLM implements prediction. A step cannot replace a predictor. |
| experiments | ExperimentPlan, ExperimentResult, HoldoutResult | ExperimentBase resolves results for existing experiment implementations. Selection and evaluation stay with the corresponding variants. |

The existing `swarmauri_core` interfaces and the matching base classes stay in place. Replace old constructor imports with imports from the modules above. Recreate the environment to avoid duplicate entry points from obsolete wheels. The default facade resolves these names without installing standard. The optional `swarmauri[standard]` extra restores the previous legacy components. Existing provider packages with separate message, conversation and toolkit dependencies can still require standard.

### Interchangeability check

Install local wheels for typing, core, base, the facade, swarmauri_model_simulated and swarmauri_model_replay together in a clean environment. Run `python -I tools/verification/verify_shared_values.py` from the repository root. This exercises all 13 original discovery keys and shares one GenerationRequest across the two model implementations. Base tests cover the serialized values and examples in `pkgs/20-bases/swarmauri_base/docs/values`.


## Verification and release hold

Run each default package’s tests/unit/test_factory.py using the installed wheels. Together they verify all 24 original factory identities. Also test the facade registry and all nine affected demo locks. The private service stages the 12 local wheels and reuses locked typing. Its Docker build and candidate tests reject swarmauri_standard.

Keep all four previous record distribution names out of release workflows. No publisher or environment change is part of this migration. Reconcile names, registration, ownership and version availability separately before any release.
