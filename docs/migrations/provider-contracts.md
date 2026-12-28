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
