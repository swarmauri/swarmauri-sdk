# Migrating interface helpers and capability contracts

Implementation code that calls a helper directly needs a dependency on `swarmauri_base`. Annotations and domain vocabulary remain in `swarmauri_core`.

| Previous import | New import | Names |
| --- | --- | --- |
| `swarmauri_core.axioms` | `swarmauri_base.axioms` | `supported_contracts` |
| `swarmauri_core.crypto.types` | `swarmauri_base.crypto.validation` | `validate_aes_gcm_nonce`, `validate_nonempty` |
| `swarmauri_core.image_gens.types` | `swarmauri_base.image_gens.keys` | `image_batch_key`, `image_artifact_key` |

```python
from swarmauri_core.axioms import IDivergence
from swarmauri_base.axioms import supported_contracts

assert supported_contracts(IDivergence.required) == {"divergence", "dissimilarity"}
```

## Implementing an interface

Existing SDK bases provide the accessors below. Third-party implementations that inherit a core interface directly must implement its abstract members. Data attributes and serialized field names are unchanged.

| Interface | Layer 20 implementation | Required method |
| --- | --- | --- |
| `IAgentConversation` | `AgentConversationMixin` | `get_conversation()` |
| `IAgentRetrieve` | `AgentRetrieveMixin` | `get_last_retrieved()` |
| `IAgentSystemContext` | `AgentSystemContextMixin` | `get_system_context()` |
| `IAgentToolkit` | `AgentToolMixin` | `get_toolkit()` |
| `IAgentVectorStore` | `AgentVectorStoreMixin` | `get_vector_store()` |
| `IChainStep` | `ChainStepBase` | `get_key()` |
| `IMaxSize` | `ConversationMaxSizeMixin` | `get_max_size()` |
| `ISystemContext` | `ConversationSystemContextMixin` | `get_system_context()` |
| `IDocument` | `DocumentBase` | `get_content()` |
| `ILiveConfig` | `LiveConfigBase` | `get_requested_modalities()` |
| `ILiveEvent` | `LiveEventBase` | `get_payload()` |
| `ILiveInput` | `LiveInputBase` | `get_payload()` |
| `IThreshold` | `MeasurementThresholdMixin` | `get_k()` |
| `IMessage` | `MessageBase` | `get_content()` |
| `IModel` | `ModelBase` | `get_capabilities()` |
| `ISkill` | `SkillBase` | `get_instructions()` |
| `IParameter` | `ParameterBase` | `get_name()` |
| `IVector` | `VectorBase` | `__len__()` |

`ILiveToolCall` is a runtime-checkable structural protocol. Supply an object with `call_id`, `tool_name`, `arguments`, and `result_for`.

Use `ConversationMaxSizeMixin` for a validated size bound. It retains the default of two messages and rejects values below two. Conversation implementations still determine which messages to retain.

Inherit `CipherSuiteBase` to get the default `lint()` implementation. Custom direct implementations of `ICipherSuite` must supply it.

`ISkillLoader` requires `discover`, `load`, `activate`, and `load_resource`. The instance-based `SkillLoaderBase` forwards activation to the provider's load method. Filesystem skills can activate through a class or instance. Compose `LocalSkillMixin` before `FileSystemSkillMixin` and `SkillBase` for named lookup across local roots.
