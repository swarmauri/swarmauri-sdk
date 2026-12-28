# Base classes outside ComponentBase and mixins

The [class inventory](base-assessment.csv) reviews all 55 top-level declarations outside the component hierarchy and named mixins at the merge of #6574. Each row links to the reviewed source. Named imports count only explicit absolute imports from base in active runtime Python files. Relative imports, re-exports and dynamic lookups require separate review. An empty cell does not establish that a class is unused.

## Original decisions

| Decision | Count | Meaning |
| --- | ---: | --- |
| Keep | 41 | Shared exceptions, runtime bindings and infrastructure have a defined role in base. |
| Refactor | 7 | Clarify runtime bindings, separate the observer root from logger injection, and align measurement helpers with their use as mixins. |
| Move | 3 | Move provider-specific exceptions, SQLite persistence and timing to their consumers or shared support. |
| Register | 4 | Give the synchronous session proxy and the three logging families a single ComponentBase identity. |

## Implementation after #6579

The CSV is the review baseline. The table below maps the 14 changed declarations to their current owners. No new distribution or discovery namespace is required.

| Reviewed declaration | Current owner and compatibility |
| --- | --- |
| SqliteRecords | SqliteTaskStore and SqliteGrantStore own their schema, identifier and conditional revision update. Both use sqlite3 transactions directly. This repeats a small amount of SQL, keeps standalone installs independent and removes table-name dispatch from base. |
| IndexErrorWithContext | swarmauri_conversation_maxsystemcontext.errors chains the original error. Base keeps the legacy catch type. Neither constructor logs code or collects frames. |
| DurationManager | Import from swarmauri_chat_support.timing. The former base module was removed. Elapsed seconds now use perf_counter. |
| ExperimentPlan | swarmauri_base.experiments.ExperimentBinding binds callbacks to a values plan. The old plan import aliases it. |
| BenchmarkPlan | swarmauri_base.benchmarks.BenchmarkBinding binds a runner and tasks to a values plan. The old plan import aliases it. |
| ProviderConnectionConfig | swarmauri_base.model_providers.ResolvedProviderConnection retains the old import and discriminator. Use portable() for a public endpoint. Credentials, transport options and raw URLs stay out of repr and model dumps. |
| PairwiseMeasurementBase | PairwiseMeasurementMixin owns Cartesian evaluation and diagnostics. The former name aliases it. |
| DistanceCompatibility | DistanceCompatibilityMixin adapts scalar distance implementations and keeps provider batch overrides. The former name aliases it. |
| PairwiseOperations | Canberra and Jaccard use MetricBase directly. The alias retains a distinct legacy mixin because aliasing its parent would invalidate the method resolution order of existing providers inheriting both it and MetricBase. |
| SyncLiveSessionBase | Registered ILiveSession component. Session properties delegate to one live session. Loop, iterator and transport remain private. A metadata dump cannot reopen a session. |
| ObserveBase | Independent registry root alongside ComponentBase. Both share _ComponentMetadata. Observers inherit neither ComponentBase nor LoggerMixin and preserve historical payload fields. |
| LoggerBase | ILogger and ObserveBase. Only the logger implementation compiles the runtime logger. |
| HandlerBase | IHandler and ObserveBase. Existing handler registrations and nested formatter selection remain active. |
| FormatterBase | IFormatter and ObserveBase. Existing formatter registrations retain their wire identity. |

Use model_dump(), model_dump_json() or portable() for plan snapshots. The legacy to_payload() method supplies in-process constructor arguments to revised() and includes runtime handles. Never send those arguments over the wire.

## Family contracts after the observer correction

Both ComponentBase and ObserveBase reach DynamicBase through the private
_ComponentMetadata parent. ServiceMixin now owns the generated id directly.
Keep these roots independent. See the [base authoring guide](../../pkgs/20-bases/swarmauri_base/swarmauri_base/AGENTS.md).

These four existing base classes now inherit behavior contracts. No new
distribution or facade namespace is introduced.

| Base | Core contract and reuse decision |
| --- | --- |
| RealtimeInputAdapterBase | IRealtimeInputAdapter.adapt returns ILiveInput. The agent and session already accept live input. A live model owns the connection and has a different responsibility. |
| RealtimeOutputAdapterBase | IRealtimeOutputAdapter.handle and ahandle consume ILiveEvent. Register variants under the output adapter base for agent round trips. |
| VisionEmbeddingBase | IVisionEmbedding.represent converts IStoredImage to RealVector. IEmbeddingModel accepts text batches and IVectorize requires fitting and text transformation. Neither describes image-only representation. |
| VisionVectorStoreBase | IVisionVectorStore.find accepts RealVector and returns ranked IStoredImage records. IRetriever returns documents for a text query and IVectorStore mandates document CRUD. The resource is VectorStore. |

The only DeepFace implementations found were in the deprecated tree. Their
path and data-frame APIs need explicit adapters if revived. For persisted
vision store configurations previously tagged Embedding, migrate the
resource to VectorStore after checking the concrete type. Register realtime
adapter variants before loading persisted agents.

Mandatory provider hooks are abstract. Implement them before instantiating
a provider. Certificate enrollment and crypto operations vary by advertised
capability. Unavailable operations fail explicitly and conflicting capability
claims are implementation errors. Envelope signing requires explicit opt-in
and a concrete canonicalization method. Byte-only signers remain byte-only.

## Mixin contract review

A host owns its resource and discriminator. A capability mixin supplies
operations under the host's identity. Existing hosts can keep their imports.

| Mixin | Contract or infrastructure role |
| --- | --- |
| PairwiseMeasurementMixin | IDissimilarity supplies the scalar and Cartesian batch contract. The mixin implements the batch and leaves evaluate abstract. |
| DistanceCompatibilityMixin | Inherits IDissimilarity and adapts legacy scalar distance implementations to evaluate. |
| LegacyPairwiseOperationsMixin | Inherits the distance adapter to preserve existing multiple inheritance order. |
| MetricChecksMixin | Uses the distance adapter and requires distance. The host supplies IMetric. The legacy distances method returns one row. |
| ProbabilityValidationMixin | IProbabilityDivergence defines the aligned probability inputs used by its hosts. |
| FDivergenceMixin | Inherits IProbabilityDivergence and requires a convex generator. |
| BregmanDivergenceMixin | Uses IDivergence and requires a potential and gradient. Its domain can extend beyond probabilities. |
| HttpTTSMixin | Implements ITextToSpeech and requires a provider payload builder. |
| JsonAudioTTSMixin | Inherits both streaming methods from HttpTTSMixin. Unary providers reject streams before building a request. |
| GuardrailMixin | IGuardrailHost covers evaluation and enforcement on a component. IGuard and IGuardrail are injected policies. |
| BoundedGenerationMixin | Shares IBoundedGeneration with TextGenerationModelBase for token encoding and bounded completion. The host implements request-level generation. |
| LoggerMixin | Injects an ILogger. Keep it outside the observation hierarchy. |
| ServiceMixin | Provides identity and service ownership fields shared by both roots. |
| TomlMixin | Provides TOML serialization on its host. |
| YamlMixin | Provides YAML serialization on its host. |

The final four are registered as infrastructure with `mixin=True` and have
no provider namespace. A configuration helper does not need a new family.

Speech consumers iterate `astream(text)` directly with `async for`. An
async generator satisfies the iterator contract. Unary providers raise
`NotImplementedError` on the first async iteration or at the synchronous
`stream(text)` call. Existing HTTP adapters must implement `_speech_payload`
even when they customize `_payload` to accept additional input types.
