# swarmauri_base/ComponentBase.py
"""Core base component and resource type definitions."""

from enum import Enum
from typing import (
    ClassVar,
    Literal,
    TypeVar,
)

from pydantic import ConfigDict, Field

from swarmauri_base._component_metadata import _ComponentMetadata
from swarmauri_base.DynamicBase import DynamicBase

###########################################
# Export Subclass Union for Legacy Support
###########################################
from swarmauri_base.DynamicBase import (
    SubclassIntersection as SubclassIntersection,
)
from swarmauri_base.DynamicBase import (
    SubclassUnion as SubclassUnion,  # noqa: PLC0414
)
from swarmauri_base.LoggerMixin import LoggerMixin

###########################################
# ComponentBase
###########################################

T = TypeVar("T", bound="ComponentBase")


@DynamicBase.register_model()
class ComponentBase(LoggerMixin, _ComponentMetadata):
    """
    Base class for all components.
    """

    _type: ClassVar[str] = "ComponentBase"

    # Instance-attribute type (to support deserialization)
    type: Literal["ComponentBase"] = "ComponentBase"
    resource: str = Field(default="ComponentBase")

    model_config = ConfigDict(extra="allow", arbitrary_types_allowed=True)


###########################################
# Resource Types Enum (This should become ResourceKinds)
###########################################
class ResourceTypes(Enum):
    """Enumeration of built-in resource type names."""

    GIT_FILTER = "GitFilter"
    PROCESS_BACKEND = "ProcessBackend"
    CREDENTIAL_PROVIDER = "CredentialProvider"
    CREDENTIAL_BROKER = "CredentialBroker"
    AUTHENTICATOR = "Authenticator"
    VAULT = "Vault"
    PERMISSION_POLICY = "PermissionPolicy"
    TASK_STORE = "TaskStore"
    TASK_MANAGER = "TaskManager"
    GRANT_STORE = "GrantStore"
    DELEGATION_SERVICE = "DelegationService"
    EXECUTION_DRIVER = "ExecutionDriver"
    EXECUTION_CONTROLLER = "ExecutionController"
    WATERMARK = "Watermark"
    WORKFLOW_DEFINITION = "WorkflowDefinition"
    DECISION_PROVIDER = "DecisionProvider"
    INTENT_RESOLVER = "IntentResolver"
    INVOKER = "Invoker"
    AUTHORITY_STRATEGY = "AuthorityStrategy"

    UNIVERSAL_BASE = "ComponentBase"
    AGENT = "Agent"
    RUN_STORE = "RunStore"
    GEO_STORE = "GeoStore"
    IMAGE_STORE = "ImageStore"
    AGENT_FACTORY = "AgentFactory"
    GUARD = "Guard"
    MODEL = "Model"
    TOOL_EXECUTOR = "ToolExecutor"
    MODEL_CATALOG = "ModelCatalog"
    PROVIDER_ERROR_MAPPER = "ProviderErrorMapper"
    MODEL_PROVIDER = "ModelProvider"
    PROVIDER_AUTH = "ProviderAuth"
    PROVIDER_ENDPOINT = "ProviderEndpoint"
    LIVE_MODEL = "LiveModel"
    LIVE_SESSION = "LiveSession"
    REALTIME_INPUT_ADAPTER = "RealtimeInputAdapter"
    REALTIME_OUTPUT_ADAPTER = "RealtimeOutputAdapter"
    CHAIN = "Chain"
    CHAIN_METHOD = "ChainMethod"
    CHUNKER = "Chunker"
    CONVERSATION = "Conversation"
    DISTANCE = "Distance"
    DOCUMENT_STORE = "DocumentStore"
    DOCUMENT = "Document"
    EMBEDDING = "Embedding"
    EXCEPTION = "Exception"
    IMAGE_GEN = "ImageGen"
    VIDEO_LIP_SYNC = "VideoLipSync"
    LLM = "LLM"
    MESSAGE = "Message"
    DISTRIBUTION = "Distribution"
    KNOWLEDGEARCHIVE = "KnowledgeArchive"
    MUTATOR = "Mutator"
    MUTATION_STRATEGY = "MutationStrategy"
    RECOMBINATOR = "Recombinator"
    ANALYZER = "Analyzer"
    ANALYZER_POOL = "AnalyzerPool"
    SELECTOR = "Selector"
    ARCHIVE = "Archive"
    TERMINATION_CRITERION = "TerminationCriterion"
    EVOLUTION_ENGINE = "EvolutionEngine"
    OPTIMIZER = "Optimizer"
    SEARCHSTRATEGY = "SearchStrategy"
    EVOLUTIONSTRATEGY = "EvolutionStrategy"
    EXPERIMENT = "Experiment"
    BENCHMARK = "Benchmark"
    MEASUREMENT = "Measurement"
    PARSER = "Parser"
    GUARDRAIL = "Guardrail"
    PROMPT = "Prompt"
    PROMPT_SAMPLER = "PromptSampler"
    STATE = "State"
    CHAINSTEP = "ChainStep"
    SCHEMA_CONVERTER = "SchemaConverter"
    SWARM = "Swarm"
    TOOLKIT = "Toolkit"
    TOOL = "Tool"
    SKILL = "Skill"
    SKILL_LOADER = "SkillLoader"
    EMBED_XMP = "EmbedXMP"
    PARAMETER = "Parameter"
    TRACE = "Trace"
    UTIL = "Util"
    VECTOR_STORE = "VectorStore"
    RETRIEVER = "Retriever"
    VECTOR = "Vector"
    VLM = "VLM"
    DATA_CONNECTOR = "DataConnector"
    CLIENT = "Client"
    BROWSER = "Browser"
    BROWSER_PAGE = "BrowserPage"
    BROWSER_CONTEXT = "BrowserContext"
    TRANSPORT = "Transport"
    HTTP_RESPONSE = "HttpResponse"
    WEBSOCKET_CONNECTION = "WebSocketConnection"
    BIDIRECTIONAL_STREAM_CONNECTION = "BidirectionalStreamConnection"
    PUBLISHER = "Publisher"
    FACTORY = "Factory"
    PIPELINE = "Pipeline"
    SERVICE_REGISTRY = "ServiceRegistry"
    TASK_MGMT_STRATEGY = "TaskMgmtStrategy"
    TOOL_LLM = "ToolLLM"
    TTS = "TTS"
    STT = "STT"
    OCR = "OCR"
    PROGRAM = "Program"
    EVALUATOR = "Evaluator"
    EVALUATOR_RESULT = "EvaluatorResult"
    EVALUATOR_POOL = "EvaluatorPool"
    RATE_LIMIT = "RateLimit"
    INNER_PRODUCT = "InnerProduct"
    QUASIMETRIC = "Quasimetric"
    DIVERGENCE = "Divergence"
    DISSIMILARITY = "Dissimilarity"
    PSEUDOSEMIMETRIC = "Pseudosemimetric"
    QUASIPSEUDOMETRIC = "Quasipseudometric"
    SEMIMETRIC = "Semimetric"
    METRIC = "Metric"
    NORM = "Norm"
    SIMILARITY = "Similarity"
    PSEUDOMETRIC = "PseudoMetric"
    SEMINORM = "SemiNorm"
    ENSEMBLE = "Ensemble"
    MIDDLEWARE = "Middleware"
    SECRET_DRIVE = "SecretDrive"
    CRYPTO = "Crypto"
    AGENT_API = "AgentAPI"
    SWARM_API = "SwarmAPI"
    CERT_SERVICE = "CertService"
    KEY_PROVIDER = "KeyProvider"
    BILLING_PROVIDER = "BillingProvider"
    LOGGER = "Logger"
    LOGGER_HANDLER = "LoggerHandler"
    LOGGER_FORMATTER = "LoggerFormatter"
    MATRIX = "Matrix"
    MRE_CRYPTO = "MreCrypto"
    PROMPT_TEMPLATE = "PromptTemplate"
    PROVENANCE = "Provenance"
    SIGNING = "Signing"
    CIPHER_SUITE = "CipherSuite"
    TRACER = "Tracer"
    TENSOR = "Tensor"
    TOKEN_SERVICE = "TokenService"
    INFERENCE_SERVER = "InferenceServer"
    IMAGE_STORAGE = "ImageStorage"
    STORAGE_ADAPTER = "StorageAdapter"
    SST = "SST"
    OAuth20AppClient = "OAuth20AppClient"
    OAuth20Login = "OAuth20Login"
    OAuth21AppClient = "OAuth21AppClient"
    OAuth21Login = "OAuth21Login"
    OIDC10AppClient = "OIDC10AppClient"
    OIDC10Login = "OIDC10Login"
