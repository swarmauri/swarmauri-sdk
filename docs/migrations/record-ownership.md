# Record ownership in the local 0.12 candidate

Publication is on hold. The [dependency inventory](record-dependencies.csv) covers the 388 runtime declarations referencing the 34 distributions from #6537 at d60383d355. Changes to the impact reporting tooling through c968f320aa do not change those contracts.

## Signing path

Install swarmauri_base 0.12 in a clean environment. Remove previous record distributions when migrating. The base wheel provides all 24 signing-path constructors directly. The values retain their public names, core contracts and domain payloads.

| Constructor module | Shared values | Variant behavior |
| --- | --- | --- |
| swarmauri_base.crypto | CryptoKeyRef, KeySummary, KeyVersionInfo, KeyDescriptor, KeySummaryPage, AEADCiphertext, WrappedKey | Key providers issue handles. OpenBao consumes a pinned key reference without exporting private key material. |
| swarmauri_base.signing | Signature, SignIntent, VerifyIntent | OpenBaoSigner implements SigningBase. Transit requests, key version checks and response handling stay in the provider. |
| swarmauri_base.provenance | Artifact, SignedArtifact, ProvenanceManifest, ProvenanceCapabilities, VerificationPolicy, VerificationResult | C2paProvenance implements ProvenanceBase. Manifest encoding and C2PA verification stay in the provider. |
| swarmauri_base.guardrails | GuardrailContext, GuardrailResult and the agent, tool, model, model provider, pipeline and workflow contexts | The allowlist and composite policies implement GuardrailBase. Install swarmauri_guardrail_default only for the allowlist policy. |

The three interim value-only packages have been removed. The guardrail policy remains in 40-standards. Consumers of the four interim packages should import the values from the modules above. This accounts for 115 declarations in the original dependency inventory.

```python
from swarmauri_core.provenance import IArtifact
from swarmauri_base.provenance import Artifact


def describe(value: IArtifact) -> str:
    return value.media_type


assert describe(Artifact(b"example", "text/plain", "test.txt")) == "text/plain"
```

## Phase 3 · Shared values and interchangeable variants

A `swarmauri-<family>-<variant>` distribution implements the family contract through the family base. Another variant can replace it at the same call site. A request, result or configuration used by multiple implementations belongs in the existing base family module. The shared value keeps its own typed contract, validation and serialized identity. It does not constitute a variant of the component consuming it.

This phase retires six distributions and resolves another 66 declarations. This left 207 declarations before phase 4. The [candidate closure](sdk-0.12-packages.csv) is an inventory and carries no publishing authorization.

| Family module under swarmauri_base | Shared constructors | Implementations and responsibility |
| --- | --- | --- |
| models | ModelCapabilities, GenerationRequest, GenerationResult, EmbeddingRequest, EmbeddingResult | SimulatedModel and ReplayModel derive from TextGenerationModelBase. Each chooses how to encode and complete the same request. |
| live_models | LiveCapabilities, LiveConfig | The OpenAI, Gemini and other live providers own session negotiation and transport behavior. `LiveCapabilities` extends `ModelCapabilities` with session features. |
| tool_llms | ProposedToolCall, ToolStep, ToolStepResult | OpenAI and Gemini produce correlated calls. The agent runner consumes them. The existing ToolLLM implements prediction. A step cannot replace a predictor. |
| experiments | ExperimentPlan, ExperimentResult, HoldoutResult | ExperimentBase resolves results for existing experiment implementations. Selection and evaluation stay with the corresponding variants. |

### Migrating callers

All 121 shared values use Pydantic validation and satisfy their existing core contracts. Import them directly, for example `from swarmauri_base.models import GenerationRequest`, then call `GenerationRequest("check")`. The redundant value-specific `*Base` imports, registry keys and entry points are removed. Behavioral bases such as `SigningBase` and `TextGenerationModelBase` retain their component lifecycle. The final migration removes the internal record factory.

Use the domain payload for interchange. Old component dumps may include identity and resource fields that the value constructors reject. Convert those dumps with the previous version’s `to_payload()` before upgrading. Preserve domain fields such as the crypto key’s `type`. Applications that customized tool contexts through `guardrail_factory` can set `tool_context_type` on their executor subclass to a compatible `ToolGuardrailContext` subclass.

Replace old constructor imports with imports from the modules above. Recreate the environment to avoid duplicate entry points from obsolete wheels. Direct imports work without installing standard. The optional `swarmauri[standard]` extra restores the previous legacy components. Existing provider packages with separate message, conversation and toolkit dependencies can still require standard.

### Phase 4 · Authorization and execution

The [authority](authority-records.md) and [execution](execution-records.md) tables cover another 29 direct constructors from 11 retired packages. This resolves 65 declarations from the original inventory and left 142 for phase 5. Use `Permission.target` for the protected object and `resource` on the wire. Save domain payloads before upgrading. Old component envelopes with extra metadata are rejected.

Four existing interchangeable implementations now live in the kernel. The old standard imports re-export the same classes. Install only the variants used by your application.

| Implementation | Package | Family base |
| --- | --- | --- |
| QuestionMessage | swarmauri_message_question | MessageBase |
| AnswerMessage | swarmauri_message_answer | MessageBase |
| Parameter | swarmauri_parameter_default | ParameterBase |
| ToolExecutor | swarmauri_toolexecutor_default | ToolExecutorBase |

The runner, tool invoker, document assistant and state-driven workflow can run without the legacy bundle. The delegated HTTPS agents demo independently uses legacy conversation, toolkit and model components.

### Phase 5 · Remaining shared values

The final 55 constructors replace 13 value-only distributions. The historical inventory now accounts for all 388 declarations. For each row, import the constructor from its family module. Consumers that only need the contract can use the corresponding core interface.

| Constructor module | Values |
| --- | --- |
| `swarmauri_base.benchmarks` | BenchmarkPlan, BenchmarkReport |
| `swarmauri_base.billing` | ProductRef, PriceRef, CheckoutIntentRef, PaymentRef, CustomerRef, PaymentMethodRef, BalanceRef, WebhookEventRef, ProductSpec, PriceSpec, CheckoutRequest, PaymentIntentRequest, SubscriptionItemSpec, SubscriptionSpec, InvoiceLineItemSpec, InvoiceSpec, SplitEntrySpec, SplitSpec, RefundRequest, CustomerSpec, PaymentMethodSpec, PayoutRequest, TransferRequest, ReportRequest, CouponSpec, PromotionSpec |
| `swarmauri_base.conversations` | CompactionPlan |
| `swarmauri_base.evaluator_results` | SubjectRef, EvaluationContext, Expectation, Evidence, EvaluationObservation, Finding, CheckResult, EvaluationResult |
| `swarmauri_base.geo_stores` | GeoPoint, GeoBounds, GeoRecord, GeoHit |
| `swarmauri_base.image_gens` | ImageArtifact |
| `swarmauri_base.key_providers` | KeySpec |
| `swarmauri_base.measurements` | MeasurementResult, ConfusionMatrix, Observation |
| `swarmauri_base.mre_crypto` | RecipientInfo, MultiRecipientEnvelope |
| `swarmauri_base.processes` | ProcessRequest, ProcessHandle, ProcessEvent, ProcessOutput |
| `swarmauri_base.image_stores` | StoredImage |
| `swarmauri_base.tools` | ToolDefinition |
| `swarmauri_base.transports` | TransportCapabilities |

The evaluation schema is available as `swarmauri_base.evaluator_results.result_schema`. Candidate and repository snapshot inputs live in `swarmauri_base.evaluator_results.subjects`. Billing provider extensions and wire keys are preserved. Use `billing_type` for the provider type and `to_payload()` for interchange.

Use `swarmauri_message_agent.AgentMessage` for assistant messages and `swarmauri_parameter_default.Parameter` for tool parameters. The runtime toolkit and tool registration adapters share `swarmauri_tool_dynamic.build_tool_from_spec`. The registered `ExpressionTool` has a stable type identifier. Caller-named tools retain their original identifiers. Only load trusted tool specifications.

### Interchangeability check

Install local wheels for typing, core, base, the facade, swarmauri_model_simulated and swarmauri_model_replay together in a clean environment. Run `python -I tools/verification/verify_shared_values.py` from the repository root. This checks the absence of all 121 retired discovery keys and shares one GenerationRequest across the two model implementations. Base tests cover the serialized values and examples in `pkgs/20-bases/swarmauri_base/docs/values`.


## Verification and release hold

Run the base shared value tests, the facade registry tests and the nine affected demo checks. The private service stages eight local wheels and reuses locked typing. Its candidate tests reject swarmauri_standard and all four interim dependencies.

Keep all four previous record distribution names out of release workflows. No publisher or environment change is part of this migration. Reconcile names, registration, ownership and version availability separately before any release.
