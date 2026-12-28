# Provider contract migration

## Execution and evaluation

Swarm returns one status record per task in input order. A timeout may be
retried up to max_retries times after the initial attempt. Other exceptions
produce a failed task. Only use timeout retries for operations safe to replay.
Rebind agent_class when loading a dump. Class objects are local configuration.

Evaluators accept subject or the legacy program keyword and return a score
and metadata pair. Accessibility evaluators now share this contract. Implement
_compute_score for custom evaluators. State providers supply deep_copy and
container backends supply _exec. Inner product and seminorm providers must
implement computation and their diagnostics.

## Calling conventions

- Call a prompt for one string. Use iter_prompts() or iter(generator) for the
  former batch iteration behavior. Templates also accept a mapping.
- Vector stores use doc_id and updated_document. Existing id, document and
  new_document call forms remain available on migrated providers. Supplying
  the same argument twice raises TypeError.
- Pass a step to add_step. Extra bindings are scoped to the added step.
  ContextChain also accepts its existing key and method arguments.
- The measurement calculation contract carries its concrete input signature
  through ParamSpec. Use typed evaluate methods for portable measurements.
- A storage provider may reject deletion with NotImplementedError. Validate
  keys first and never interpret rejection as a successful deletion.
- Implement verify_http on proof verifiers. Header-based implementations call
  _verify_header with their verification callback. Full-request verifiers
  retain their own request processing.

## Resource identity

Existing family models normalize historical tags when a payload is loaded
through that family. Select the family with the registry and the type tag
before migration. The old Crypto tag alone cannot identify a signing,
certificate, key, MRE or token service.

| Historical resource | Current resource |
| --- | --- |
| Crypto | CertService, KeyProvider, MreCrypto, Signing or TokenService |
| ComponentBase | DataConnector, SkillLoader or Client |
| Transport on AwsEventStreamClient | Client |
| Prompt on templates | PromptTemplate |
| Formatter or Handler | LoggerFormatter or LoggerHandler |

EmbedXMP keeps its existing tag. Agent and document store resources remain
strings during validation. Observer resources stay excluded from dumps.
Use the registered subtype name for type and reject arbitrary discriminators.

## Nested component restoration

Import provider packages before loading models. FullUnion includes the
registered parent as well as its variants when historical configurations
can contain that parent. SubclassUnion constrains members to concrete
registered variants for language models, live models and tool executors.
Fields requiring both a family and extra capabilities should use
SubclassIntersection. Never import a class named by untrusted payload data.

Provider secrets and live sessions remain local. Rebind credentials and
start a new session after restoring public configuration.

## Wire shapes and default implementations

Import TextContent, ImageUrlContent and contentItem from
swarmauri_specs.messages. Legacy values and base imports re-export the same
objects. Python 3.11 uses a validation adapter in values because Pydantic
requires the TypedDict backport there. Specs has no runtime dependencies.

Use swarmauri_ratelimit_tokenbucket.TokenBucketRateLimit for token accounting
and swarmauri_serviceregistry_default.ServiceRegistry for dictionary-backed
service discovery. Implement the corresponding core operations in other
backends. Base classes provide identity and configuration boundaries.

## Payload and import migration

Use swarmauri_values.messages.Message for portable role and content data.
For role-specific fields, replace imports from swarmauri_values.messages
with the registered owners below. The six old role classes are removed.
Their stored JSON discriminators, identifiers and role defaults are unchanged.
Use JSON for migration. Pickled instances referencing removed classes require
conversion with the previous version. UsageData remains exported by values.

LiveInputData and LiveEventData are portable records. Existing Base aliases
and serialized tags remain readable. ProviderAuth and ProviderEndpoint accept
their former ModelProvider tag on read. Untagged recipe parameters still
decode as ParameterBase. Explicit unknown parameter types are rejected.

## Final ownership review

The trace covered named references in SDK Python, Markdown, notebooks, RST
and TOML. External installations were outside the scan. Public abstract
contracts without an active consumer stay available for compatibility.
These contracts alone do not require new provider packages.

| Declaration | Evidence and decision |
| --- | --- |
| IAgentCommands | Re-exported by the family with a historical Celery implementation in the retired tree. Retain the abstract invoke contract. |
| IAgentRouterCRUD | Re-exported by the family. Retain the abstract create_route contract. |
| IExportConf | Documented in core. Retain the abstract to_dict contract. |
| IAgentParser | Documented in core. Retain the abstract parser contract. |
| IBrowserDialog | Re-exported by the family. Retain the abstract accept contract. |
| IBrowserDownload | Re-exported by the family. Retain the abstract save_as contract. |
| IBrowserFrame | Re-exported by the family. Retain the abstract evaluate_handle contract. |
| IBrowserLocator | Re-exported by the family. Retain the abstract click contract. |
| IChainContextLoader | Only its declaration module matched. Retain the abstract load_context contract. |
| IChainFactory | Only its declaration module matched. Retain the abstract create_chain contract. |
| IExperimentDocument | Only its declaration module matched. Retain the abstract parameters contract. |
| IFit | Only its declaration module matched. Retain the abstract fit contract. |
| IAgentRegistrationAPI | Only its declaration module matched. Retain the abstract register_agent contract. |
| ISwarmAPI | Only its declaration module matched. Retain the abstract dispatch_request contract. |
| ITransactional | Only its declaration module matched. Retain the abstract begin_transaction contract. |
| IVectorNorm | Only its declaration module matched. Retain the abstract l1_norm contract. |
| IVectorMeta | Only its declaration module matched. Retain the abstract id contract. |
| IVectorProduct | Only its declaration module matched. Retain the abstract dot_product contract. |
| IVectorTransform | Only its declaration module matched. Retain the abstract translate contract. |
| AssessmentResult | Keep the deterministic fail, unknown, pass reduction. ThresholdEvaluatorBase owns configurable criteria and evaluation. |
| LiveEventBase | Rename the record to LiveEventData and retain the legacy alias and tag. |
| LiveInputBase | Rename the record to LiveInputData and retain the legacy alias and tag. |
| BinaryComparison | Keep pure projections from recorded counts. There is no provider selection or configurable comparison policy here. |
| AgentMessage | Move fields and defaults to swarmauri_message_agent.AgentMessage. |
| AnswerMessage | Move fields and defaults to swarmauri_message_answer.AnswerMessage. |
| FunctionMessage | Move fields and defaults to swarmauri_message_function.FunctionMessage. |
| HumanMessage | Move fields and defaults to swarmauri_message_human.HumanMessage. |
| QuestionMessage | Move fields and defaults to swarmauri_message_question.QuestionMessage. |
| SystemMessage | Move fields and defaults to swarmauri_message_system.SystemMessage. |
| Vector | Keep validated coordinates and a single strict dot product with Python integer accumulation. |
| RealtimeAgentBase | Restore registered live models and collaborators. Leave live sessions out of serialized configuration. |
| ChainContextBase | Restore registered steps and their nested methods by discriminator. |
| PromptContextChainBase | Preserve supplied response matrices and registered prompt matrices on reload. |
| IndexErrorWithContext | Retain the original catch type so existing conversation clients can catch specialized failures. |
| EnsembleBase | Restore registered models. Keep the insertion-order fallback in the overridable selection hook until another routing policy exists. |
| GuardrailBase | Keep claim optional for stateless rules. Only admitted rules enter the claim sequence. |
| ProviderAuthBase | Use ProviderAuth identity. Normalize legacy ModelProvider payloads and exclude secrets. |
| ProviderEndpointBase | Use ProviderEndpoint identity. Normalize legacy ModelProvider payloads on this family only. |
| ModelBase | Retain the shared host and preserve registered nested component fields. |
| ToolBase | Restore registered parameters. Untagged recipe dictionaries use ParameterBase. Unknown tags fail validation. |
| JsonAudioTTSMixin | Keep the unary WAV default. Test omitted paths and rejection of streaming before any request. |
| VectorBase | Inherit the portable dot product. Keep explicit NumPy conversion at the component boundary. |
