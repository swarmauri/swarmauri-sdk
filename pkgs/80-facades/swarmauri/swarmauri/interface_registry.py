# interface_registry.py

"""
interface_registry.py

Centralized registry for mapping resource kinds to their validation interfaces.
Provides mechanisms to retrieve and manage interface classes based on resource
namespaces.
"""

import importlib
import logging
from typing import Any

# Configure logging
logger = logging.getLogger(__name__)


class InterfaceRegistry:
    """
    InterfaceRegistry

    A centralized registry for mapping resource kinds to their corresponding
    interface classes.
    Provides methods to retrieve and manage interface classes based on resource
    namespaces.
    """

    INTERFACE_IMPORT_PATHS: dict[str, str | None] = {
        "swarmauri.executions": (
            "swarmauri_base.executions.ExecutionControllerBase"
        ),
        "swarmauri.execution_drivers": (
            "swarmauri_base.executions.ExecutionDriverBase"
        ),
        "swarmauri.tasks": "swarmauri_base.tasks.TaskManagerBase",
        "swarmauri.task_stores": "swarmauri_base.tasks.TaskStoreBase",
        "swarmauri.permissions": (
            "swarmauri_base.permissions.PermissionPolicyBase"
        ),
        "swarmauri.delegations": (
            "swarmauri_base.delegation.DelegationServiceBase"
        ),
        "swarmauri.grant_stores": "swarmauri_base.delegation.GrantStoreBase",
        "swarmauri.invocations": "swarmauri_base.invocations.InvokerBase",
        "swarmauri.inference_servers": (
            "swarmauri_base.inference_servers.InferenceServerBase"
        ),
        "swarmauri.authority_strategies": (
            "swarmauri_base.invocations.AuthorityStrategyBase"
        ),
        "swarmauri.workflows": (
            "swarmauri_base.workflows.WorkflowDefinitionBase"
        ),
        "swarmauri.run_stores": "swarmauri_base.run_stores.RunStoreBase",
        "swarmauri.geo_stores": "swarmauri_base.geo_stores.GeoStoreBase",
        "swarmauri.image_stores": "swarmauri_base.image_stores.ImageStoreBase",
        "swarmauri.pseudometrics": (
            "swarmauri_base.pseudometrics.PseudometricBase"
        ),
        "swarmauri.semimetrics": "swarmauri_base.semimetrics.SemimetricBase",
        "swarmauri.divergences": "swarmauri_base.divergences.DivergenceBase",
        "swarmauri.metrics": "swarmauri_base.metrics.MetricBase",
        "swarmauri.agents": "swarmauri_base.agents.AgentBase",
        "swarmauri.chains": "swarmauri_base.chains.ChainBase",
        "swarmauri.chunkers": "swarmauri_base.chunkers.ChunkerBase",
        "swarmauri.conversations": (
            "swarmauri_base.conversations.ConversationBase"
        ),
        "swarmauri.dataconnectors": (
            "swarmauri_base.dataconnectors.DataConnectorBase"
        ),
        "swarmauri.billing_providers": (
            "swarmauri_base.billing.BillingProviderBase"
        ),
        "swarmauri.decorators": None,
        # Deprecated compatibility namespace scheduled for removal in v0.12.0.
        "swarmauri.quasimetrics": (
            "swarmauri_base.quasimetrics.QuasimetricBase"
        ),
        "swarmauri.documents": "swarmauri_base.documents.DocumentBase",
        "swarmauri.embeddings": "swarmauri_base.embeddings.EmbeddingBase",
        "swarmauri.exceptions": None,
        "swarmauri.factories": "swarmauri_base.factories.FactoryBase",
        "swarmauri.image_gens": "swarmauri_base.image_gens.ImageGenBase",
        "swarmauri.llms": "swarmauri_base.llms.LLMBase",
        "swarmauri.live_models": ("swarmauri_base.live_models.LiveModelBase"),
        "swarmauri.model_providers": (
            "swarmauri_base.model_providers.ModelProviderBase"
        ),
        "swarmauri.tool_llms": "swarmauri_base.tool_llms.ToolLLMBase",
        "swarmauri.tts": "swarmauri_base.tts.TTSBase",
        "swarmauri.video_lipsync": (
            "swarmauri_base.video_lipsync.LipSyncBase"
        ),
        "swarmauri.ocrs": "swarmauri_base.ocrs.OCRBase",
        "swarmauri.stt": "swarmauri_base.stt.STTBase",
        "swarmauri.image_storage": "swarmauri_base.storage.ImageStorageBase",
        "swarmauri.storage_adapters": (
            "swarmauri_base.storage.StorageAdapterBase"
        ),
        "swarmauri.vlms": "swarmauri_base.vlms.VLMBase",
        "swarmauri.distributions": (
            "swarmauri_base.distributions.DistributionBase"
        ),
        "swarmauri.evaluators": "swarmauri_core.evaluators.IEvaluator",
        "swarmauri.knowledge_archives": (
            "swarmauri_base.knowledge_archives.KnowledgeArchiveBase"
        ),
        "swarmauri.analyzer_pools": (
            "swarmauri_base.analyzer_pools.AnalyzerPoolBase"
        ),
        "swarmauri.analyzers": "swarmauri_base.analyzers.AnalyzerBase",
        "swarmauri.archives": "swarmauri_base.archives.ArchiveBase",
        "swarmauri.evolution": "swarmauri_base.evolution.EvolutionEngineBase",
        "swarmauri.mutation_strategies": (
            "swarmauri_base.mutation_strategies.MutationStrategyBase"
        ),
        "swarmauri.mutators": "swarmauri_base.mutators.MutatorBase",
        "swarmauri.recombinators": (
            "swarmauri_base.recombinators.RecombinatorBase"
        ),
        "swarmauri.selectors": "swarmauri_base.selectors.SelectorBase",
        "swarmauri.termination_criteria": (
            "swarmauri_base.termination_criteria.TerminationCriterionBase"
        ),
        "swarmauri.optimizers": "swarmauri_base.optimizers.OptimizerBase",
        "swarmauri.search_strategies": (
            "swarmauri_base.search_strategies.SearchStrategyBase"
        ),
        "swarmauri.evolution_strategies": (
            "swarmauri_base.evolution_strategies.EvolutionStrategyBase"
        ),
        "swarmauri.models": "swarmauri_base.models.ModelBase",
        "swarmauri.experiments": "swarmauri_base.experiments.ExperimentBase",
        "swarmauri.benchmarks": "swarmauri_base.benchmarks.BenchmarkBase",
        "swarmauri.guardrails": "swarmauri_base.guardrails.GuardrailBase",
        "swarmauri.watermarks": (
            "swarmauri_base.watermarks.WatermarkEmbedderBase"
        ),
        "swarmauri.measurements": (
            "swarmauri_base.measurements.MeasurementBase"
        ),
        "swarmauri.messages": "swarmauri_base.messages.MessageBase",
        "swarmauri.middlewares": "swarmauri_base.middlewares.MiddlewareBase",
        "swarmauri.parsers": "swarmauri_base.parsers.ParserBase",
        "swarmauri.pipelines": "swarmauri_base.pipelines.PipelineBase",
        "swarmauri.prompts": "swarmauri_base.prompts.PromptBase",
        "swarmauri.prompt_templates": (
            "swarmauri_base.prompt_templates.PromptTemplateBase"
        ),
        "swarmauri.plugins": None,
        "swarmauri.schema_converters": (
            "swarmauri_base.schema_converters.SchemaConverterBase"
        ),
        "swarmauri.retrievers": ("swarmauri_base.retrievers.RetrieverBase"),
        "swarmauri.skills": "swarmauri_base.skills.SkillBase",
        "swarmauri.similarities": (
            "swarmauri_base.similarities.SimilarityBase"
        ),
        "swarmauri.service_registries": (
            "swarmauri_base.service_registries.ServiceRegistryBase"
        ),
        "swarmauri.state": "swarmauri_base.state.StateBase",
        "swarmauri.swarms": "swarmauri_base.swarms.SwarmBase",
        "swarmauri.task_mgmt_strategies": (
            "swarmauri_base.task_mgmt_strategies.TaskMgmtStrategyBase"
        ),
        "swarmauri.toolkits": "swarmauri_base.toolkits.ToolkitBase",
        "swarmauri.clients": "swarmauri_base.clients.ClientBase",
        "swarmauri.browsers": "swarmauri_base.browsers.BrowserBase",
        "swarmauri.credential_providers": (
            "swarmauri_base.credential_providers.CredentialProviderBase"
        ),
        "swarmauri.credential_brokers": (
            "swarmauri_base.credential_brokers.CredentialBrokerBase"
        ),
        "swarmauri.vaults": "swarmauri_base.vaults.VaultBase",
        "swarmauri.authenticators": (
            "swarmauri_base.authenticators.AuthenticatorBase"
        ),
        "swarmauri.parameters": "swarmauri_base.tools.ParameterBase",
        "swarmauri.tool_executors": "swarmauri_base.tools.ToolExecutorBase",
        "swarmauri.tools": "swarmauri_base.tools.ToolBase",
        "swarmauri.tracing": None,
        "swarmauri.transports": "swarmauri_base.transports.TransportBase",
        "swarmauri.utils": None,
        "swarmauri.vector_stores": (
            "swarmauri_base.vector_stores.VectorStoreBase"
        ),
        "swarmauri.vectors": "swarmauri_base.vectors.VectorBase",
        "swarmauri.mre_cryptos": "swarmauri_base.mre_crypto.MreCryptoBase",
        "swarmauri.crypto": "swarmauri_base.crypto.CryptoBase",
        "swarmauri.cryptos": "swarmauri_base.crypto.CryptoBase",
        "swarmauri.cipher_suites": (
            "swarmauri_base.cipher_suites.CipherSuiteBase"
        ),
        "swarmauri.pop_signers": "swarmauri_base.pop.PopSigningBase",
        "swarmauri.pop_verifiers": "swarmauri_base.pop.PopVerifierBase",
        "swarmauri.provenance": "swarmauri_base.provenance.ProvenanceBase",
        "swarmauri.cert_services": "swarmauri_base.certs.CertServiceBase",
        "swarmauri.certs": "swarmauri_base.certs.CertServiceBase",
        "swarmauri.signings": "swarmauri_base.signing.SigningBase",
        "swarmauri.key_providers": (
            "swarmauri_base.key_providers.KeyProviderBase"
        ),
        "swarmauri.logger_formatters": (
            "swarmauri_base.logger_formatters.FormatterBase"
        ),
        "swarmauri.loggers": "swarmauri_base.loggers.LoggerBase",
        "swarmauri.logger_handlers": (
            "swarmauri_base.logger_handlers.HandlerBase"
        ),
        "swarmauri.rate_limits": "swarmauri_base.rate_limits.RateLimitBase",
        "swarmauri.mre_crypto": "swarmauri_base.mre_crypto.MreCryptoBase",
        "swarmauri.tokens": "swarmauri_base.tokens.TokenServiceBase",
    }

    INTERFACE_REGISTRY: dict[str, type[Any] | None] = {
        key: None for key in INTERFACE_IMPORT_PATHS
    }

    @classmethod
    def get_interface_for_resource(
        cls, resource_kind: str
    ) -> type[Any] | None:
        """
        Retrieve the interface class for a given resource kind.

        :param resource_kind: The namespace or resource kind (e.g.,
            "swarmauri.conversations").
        :return: The corresponding interface class if registered; otherwise,
            None.
        :raises KeyError: If the resource kind is not registered.
        """
        if resource_kind not in cls.INTERFACE_REGISTRY:
            logger.error(
                f"No interface registered for resource kind: {resource_kind}"
            )
            raise KeyError(
                f"No interface registered for resource kind: {resource_kind}"
            )
        interface = cls.INTERFACE_REGISTRY[resource_kind]
        if interface is None and cls.INTERFACE_IMPORT_PATHS.get(resource_kind):
            module_path = cls.INTERFACE_IMPORT_PATHS[resource_kind]
            if module_path is not None:
                class_name = module_path.rsplit(".", 1)[1]
                module = importlib.import_module(module_path)
                interface = getattr(module, class_name)
                cls.INTERFACE_REGISTRY[resource_kind] = interface
        if interface is None:
            logger.warning(
                f"Resource kind '{resource_kind}' has no associated interface."
            )
        else:
            logger.debug(
                f"Retrieved interface '{interface.__name__}' for resource "
                f"kind '{resource_kind}'."
            )

        return interface

    @classmethod
    def register_interface(
        cls, resource_kind: str, interface_class: type[Any] | None
    ) -> None:
        """
        Register or update the interface class for a given resource kind.

        :param resource_kind: The namespace or resource kind (e.g.,
            "swarmauri.conversations").
        :param interface_class: The interface class to associate with the
            resource kind.
                                If None, removes the existing association.
        """
        if not isinstance(resource_kind, str):
            logger.error("Resource kind must be a string.")
            raise ValueError("Resource kind must be a string.")

        cls.INTERFACE_REGISTRY[resource_kind] = interface_class
        if interface_class:
            cls.INTERFACE_IMPORT_PATHS[resource_kind] = (
                f"{interface_class.__module__}.{interface_class.__name__}"
            )
            logger.info(
                f"Registered interface '{interface_class.__name__}' for "
                f"resource kind '{resource_kind}'."
            )
        else:
            cls.INTERFACE_IMPORT_PATHS[resource_kind] = None
            logger.info(
                f"Removed interface association for resource kind "
                f"'{resource_kind}'."
            )

    @classmethod
    def unregister_interface(cls, resource_kind: str) -> None:
        """
        Unregister the interface class for a given resource kind.

        :param resource_kind: The namespace or resource kind to unregister.
        """
        cls.register_interface(resource_kind, None)

    @classmethod
    def list_registered_interfaces(cls) -> dict[str, type[Any] | None]:
        """
        List all registered resource kinds and their corresponding interfaces.

        :return: A dictionary mapping resource kinds to their interface
            classes.
        """
        return cls.INTERFACE_REGISTRY.copy()

    @classmethod
    def list_registered_namespaces(cls) -> list[str]:
        """
        Lists all registered interface namespaces.

        :return: A list of registered namespace strings.
        """
        namespaces = list(cls.INTERFACE_REGISTRY.keys()).copy()
        logger.debug(f"Registered namespaces retrieved: {namespaces}")
        return namespaces
