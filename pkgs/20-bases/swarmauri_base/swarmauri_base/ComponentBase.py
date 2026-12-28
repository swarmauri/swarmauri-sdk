# swarmauri_base/ComponentBase.py
"""Core base component and resource type definitions."""

from enum import Enum
from typing import (
    ClassVar,
    Literal,
    TypeVar,
)

from pydantic import ConfigDict, Field

from swarmauri_base.DynamicBase import DynamicBase

###########################################
# Export Subclass Union for Legacy Support
###########################################
from swarmauri_base.DynamicBase import (
    SubclassIntersection as SubclassIntersection,
    SubclassUnion as SubclassUnion,  # noqa: PLC0414
)
from swarmauri_base.LoggerMixin import LoggerMixin
from swarmauri_base.ServiceMixin import ServiceMixin
from swarmauri_base.TomlMixin import TomlMixin
from swarmauri_base.YamlMixin import YamlMixin

###########################################
# ComponentBase
###########################################

T = TypeVar("T", bound="ComponentBase")


@DynamicBase.register_model()
class ComponentBase(
    LoggerMixin, YamlMixin, TomlMixin, ServiceMixin, DynamicBase
):
    """
    Base class for all components.
    """

    _type: ClassVar[str] = "ComponentBase"

    # Instance-attribute type (to support deserialization)
    type: Literal["ComponentBase"] = "ComponentBase"
    name: str | None = None
    resource: str = Field(default="ComponentBase")
    version: str = "0.1.0"

    model_config = ConfigDict(extra="allow", arbitrary_types_allowed=True)


###########################################
# Resource Types Enum (This should become ResourceKinds)
###########################################
class ResourceTypes(Enum):
    """Enumeration of built-in resource type names."""

    CREDENTIAL_PROVIDER = "CredentialProvider"
    CREDENTIAL_BROKER = "CredentialBroker"
    AUTHENTICATOR = "Authenticator"
    VAULT = "Vault"
    SUBJECT_REF = "SubjectRef"
    EVALUATION_CONTEXT = "EvaluationContext"
    EXPECTATION = "Expectation"
    EVIDENCE = "Evidence"
    EVALUATION_OBSERVATION = "EvaluationObservation"
    FINDING = "Finding"
    CHECK_RESULT = "CheckResult"
    EVALUATION_RESULT = "EvaluationResult"
    PERMISSION_POLICY = "PermissionPolicy"
    TASK_STORE = "TaskStore"
    TASK_MANAGER = "TaskManager"
    GRANT_STORE = "GrantStore"
    DELEGATION_SERVICE = "DelegationService"
    EXECUTION_DRIVER = "ExecutionDriver"
    EXECUTION_CONTROLLER = "ExecutionController"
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
    BENCHMARK_PLAN = "BenchmarkPlan"
    BENCHMARK_REPORT = "BenchmarkReport"
    MEASUREMENT_RESULT = "MeasurementResult"
    CONFUSION_MATRIX = "ConfusionMatrix"
    OBSERVATION = "Observation"
    TOOL_EXECUTOR = "ToolExecutor"
    MODEL_CATALOG = "ModelCatalog"
    PROVIDER_ERROR_MAPPER = "ProviderErrorMapper"
    MODEL_PROVIDER = "ModelProvider"
    LIVE_MODEL = "LiveModel"
    LIVE_SESSION = "LiveSession"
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
    OPTIMIZER = "Optimizer"
    SEARCHSTRATEGY = "SearchStrategy"
    EVOLUTIONSTRATEGY = "EvolutionStrategy"
    EXPERIMENT = "Experiment"
    BENCHMARK = "Benchmark"
    MEASUREMENT = "Measurement"
    PARSER = "Parser"
    COMPACTION_PLAN = "CompactionPlan"
    GEO_POINT = "GeoPoint"
    GEO_BOUNDS = "GeoBounds"
    GEO_RECORD = "GeoRecord"
    GEO_HIT = "GeoHit"
    IMAGE_ARTIFACT = "ImageArtifact"
    STORED_IMAGE = "StoredImage"
    PROCESS_REQUEST = "ProcessRequest"
    PROCESS_HANDLE = "ProcessHandle"
    PROCESS_EVENT = "ProcessEvent"
    PROCESS_OUTPUT = "ProcessOutput"
    TOOL_DEFINITION = "ToolDefinition"
    RECIPIENT_INFO = "RecipientInfo"
    MULTI_RECIPIENT_ENVELOPE = "MultiRecipientEnvelope"
    KEY_SPEC = "KeySpec"
    TRANSPORT_CAPABILITIES = "TransportCapabilities"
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
    TRANSPORT = "Transport"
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
    BILLING_PRODUCT_REF = "ProductRef"
    BILLING_PRICE_REF = "PriceRef"
    BILLING_CHECKOUT_INTENT_REF = "CheckoutIntentRef"
    BILLING_PAYMENT_REF = "PaymentRef"
    BILLING_CUSTOMER_REF = "CustomerRef"
    BILLING_PAYMENT_METHOD_REF = "PaymentMethodRef"
    BILLING_BALANCE_REF = "BalanceRef"
    BILLING_WEBHOOK_EVENT_REF = "WebhookEventRef"
    BILLING_PRODUCT_SPEC = "ProductSpec"
    BILLING_PRICE_SPEC = "PriceSpec"
    BILLING_CHECKOUT_REQUEST = "CheckoutRequest"
    BILLING_PAYMENT_INTENT_REQUEST = "PaymentIntentRequest"
    BILLING_SUBSCRIPTION_ITEM_SPEC = "SubscriptionItemSpec"
    BILLING_SUBSCRIPTION_SPEC = "SubscriptionSpec"
    BILLING_INVOICE_LINE_ITEM_SPEC = "InvoiceLineItemSpec"
    BILLING_INVOICE_SPEC = "InvoiceSpec"
    BILLING_SPLIT_ENTRY_SPEC = "SplitEntrySpec"
    BILLING_SPLIT_SPEC = "SplitSpec"
    BILLING_REFUND_REQUEST = "RefundRequest"
    BILLING_CUSTOMER_SPEC = "CustomerSpec"
    BILLING_PAYMENT_METHOD_SPEC = "PaymentMethodSpec"
    BILLING_PAYOUT_REQUEST = "PayoutRequest"
    BILLING_TRANSFER_REQUEST = "TransferRequest"
    BILLING_REPORT_REQUEST = "ReportRequest"
    BILLING_COUPON_SPEC = "CouponSpec"
    BILLING_PROMOTION_SPEC = "PromotionSpec"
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
