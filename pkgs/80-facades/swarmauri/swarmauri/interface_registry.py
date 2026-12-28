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
        "swarmauri.verification_results": (
            "swarmauri_base.provenance.VerificationResultBase"
        ),
        "swarmauri.verification_policies": (
            "swarmauri_base.provenance.VerificationPolicyBase"
        ),
        "swarmauri.provenance_capabilities": (
            "swarmauri_base.provenance.ProvenanceCapabilitiesBase"
        ),
        "swarmauri.signed_artifacts": (
            "swarmauri_base.provenance.SignedArtifactBase"
        ),
        "swarmauri.provenance_manifests": (
            "swarmauri_base.provenance.ProvenanceManifestBase"
        ),
        "swarmauri.artifacts": "swarmauri_base.provenance.ArtifactBase",
        "swarmauri.generation_results": (
            "swarmauri_base.models.GenerationResultBase"
        ),
        "swarmauri.generation_requests": (
            "swarmauri_base.models.GenerationRequestBase"
        ),
        "swarmauri.embedding_results": (
            "swarmauri_base.models.EmbeddingResultBase"
        ),
        "swarmauri.embedding_requests": (
            "swarmauri_base.models.EmbeddingRequestBase"
        ),
        "swarmauri.observations": (
            "swarmauri_base.measurements.ObservationBase"
        ),
        "swarmauri.confusion_matrices": (
            "swarmauri_base.measurements.ConfusionMatrixBase"
        ),
        "swarmauri.measurement_results": (
            "swarmauri_base.measurements.MeasurementResultBase"
        ),
        "swarmauri.holdout_results": (
            "swarmauri_base.experiments.HoldoutResultBase"
        ),
        "swarmauri.experiment_results": (
            "swarmauri_base.experiments.ExperimentResultBase"
        ),
        "swarmauri.experiment_plans": (
            "swarmauri_base.experiments.ExperimentPlanBase"
        ),
        "swarmauri.benchmark_reports": (
            "swarmauri_base.benchmarks.BenchmarkReportBase"
        ),
        "swarmauri.benchmark_plans": (
            "swarmauri_base.benchmarks.BenchmarkPlanBase"
        ),
        "swarmauri.vault_statuses": (
            "swarmauri_base.credential_use.VaultStatusBase"
        ),
        "swarmauri.credential_use_results": (
            "swarmauri_base.credential_use.CredentialUseResultBase"
        ),
        "swarmauri.credential_requests": (
            "swarmauri_base.credential_use.CredentialRequestBase"
        ),
        "swarmauri.credential_targets": (
            "swarmauri_base.credential_use.CredentialTargetBase"
        ),
        "swarmauri.credential_refs": (
            "swarmauri_base.credential_use.CredentialRefBase"
        ),
        "swarmauri.aead_ciphertexts": (
            "swarmauri_base.crypto.AEADCiphertextBase"
        ),
        "swarmauri.agent_guardrail_contexts": (
            "swarmauri_base.guardrails.AgentGuardrailContextBase"
        ),
        "swarmauri.authorization_decisions": (
            "swarmauri_base.permissions.AuthorizationDecisionBase"
        ),
        "swarmauri.billing_balance_refs": (
            "swarmauri_base.billing.BalanceRefBase"
        ),
        "swarmauri.billing_checkout_intent_refs": (
            "swarmauri_base.billing.CheckoutIntentRefBase"
        ),
        "swarmauri.billing_checkout_requests": (
            "swarmauri_base.billing.CheckoutRequestBase"
        ),
        "swarmauri.billing_coupon_specs": (
            "swarmauri_base.billing.CouponSpecBase"
        ),
        "swarmauri.billing_customer_refs": (
            "swarmauri_base.billing.CustomerRefBase"
        ),
        "swarmauri.billing_customer_specs": (
            "swarmauri_base.billing.CustomerSpecBase"
        ),
        "swarmauri.billing_invoice_line_item_specs": (
            "swarmauri_base.billing.InvoiceLineItemSpecBase"
        ),
        "swarmauri.billing_invoice_specs": (
            "swarmauri_base.billing.InvoiceSpecBase"
        ),
        "swarmauri.billing_payment_intent_requests": (
            "swarmauri_base.billing.PaymentIntentRequestBase"
        ),
        "swarmauri.billing_payment_method_refs": (
            "swarmauri_base.billing.PaymentMethodRefBase"
        ),
        "swarmauri.billing_payment_method_specs": (
            "swarmauri_base.billing.PaymentMethodSpecBase"
        ),
        "swarmauri.billing_payment_refs": (
            "swarmauri_base.billing.PaymentRefBase"
        ),
        "swarmauri.billing_payout_requests": (
            "swarmauri_base.billing.PayoutRequestBase"
        ),
        "swarmauri.billing_price_refs": "swarmauri_base.billing.PriceRefBase",
        "swarmauri.billing_price_specs": (
            "swarmauri_base.billing.PriceSpecBase"
        ),
        "swarmauri.billing_product_refs": (
            "swarmauri_base.billing.ProductRefBase"
        ),
        "swarmauri.billing_product_specs": (
            "swarmauri_base.billing.ProductSpecBase"
        ),
        "swarmauri.billing_promotion_specs": (
            "swarmauri_base.billing.PromotionSpecBase"
        ),
        "swarmauri.billing_refund_requests": (
            "swarmauri_base.billing.RefundRequestBase"
        ),
        "swarmauri.billing_report_requests": (
            "swarmauri_base.billing.ReportRequestBase"
        ),
        "swarmauri.billing_split_entry_specs": (
            "swarmauri_base.billing.SplitEntrySpecBase"
        ),
        "swarmauri.billing_split_specs": (
            "swarmauri_base.billing.SplitSpecBase"
        ),
        "swarmauri.billing_subscription_item_specs": (
            "swarmauri_base.billing.SubscriptionItemSpecBase"
        ),
        "swarmauri.billing_subscription_specs": (
            "swarmauri_base.billing.SubscriptionSpecBase"
        ),
        "swarmauri.billing_transfer_requests": (
            "swarmauri_base.billing.TransferRequestBase"
        ),
        "swarmauri.billing_webhook_event_refs": (
            "swarmauri_base.billing.WebhookEventRefBase"
        ),
        "swarmauri.check_results": (
            "swarmauri_base.evaluator_results.CheckResultBase"
        ),
        "swarmauri.cnf_bindings": "swarmauri_base.pop.CnfBindingBase",
        "swarmauri.compaction_plans": (
            "swarmauri_base.conversations.CompactionPlanBase"
        ),
        "swarmauri.crypto_key_refs": "swarmauri_base.crypto.CryptoKeyRefBase",
        "swarmauri.decision_observations": (
            "swarmauri_base.decisions.DecisionObservationBase"
        ),
        "swarmauri.decisions": "swarmauri_base.decisions.DecisionBase",
        "swarmauri.delegated_credentials": (
            "swarmauri_base.delegation.DelegatedCredentialBase"
        ),
        "swarmauri.driver_steps": "swarmauri_base.executions.DriverStepBase",
        "swarmauri.edge_authorization_bindings": (
            "swarmauri_base.invocations.EdgeAuthorizationBindingBase"
        ),
        "swarmauri.edge_definitions": (
            "swarmauri_base.workflows.EdgeDefinitionBase"
        ),
        "swarmauri.evaluation_contexts": (
            "swarmauri_base.evaluator_results.EvaluationContextBase"
        ),
        "swarmauri.evaluation_observations": (
            "swarmauri_base.evaluator_results.EvaluationObservationBase"
        ),
        "swarmauri.evaluation_results": (
            "swarmauri_base.evaluator_results.EvaluationResultBase"
        ),
        "swarmauri.evidence": "swarmauri_base.evaluator_results.EvidenceBase",
        "swarmauri.execution_capabilities": (
            "swarmauri_base.executions.ExecutionCapabilitiesBase"
        ),
        "swarmauri.execution_snapshots": (
            "swarmauri_base.executions.ExecutionSnapshotBase"
        ),
        "swarmauri.expectations": (
            "swarmauri_base.evaluator_results.ExpectationBase"
        ),
        "swarmauri.findings": "swarmauri_base.evaluator_results.FindingBase",
        "swarmauri.geo_bounds": "swarmauri_base.geo_stores.GeoBoundsBase",
        "swarmauri.geo_hits": "swarmauri_base.geo_stores.GeoHitBase",
        "swarmauri.geo_points": "swarmauri_base.geo_stores.GeoPointBase",
        "swarmauri.geo_records": "swarmauri_base.geo_stores.GeoRecordBase",
        "swarmauri.grants": "swarmauri_base.delegation.GrantBase",
        "swarmauri.graph_definitions": (
            "swarmauri_base.workflows.GraphDefinitionBase"
        ),
        "swarmauri.guardrail_contexts": (
            "swarmauri_base.guardrails.GuardrailContextBase"
        ),
        "swarmauri.guardrail_results": (
            "swarmauri_base.guardrails.GuardrailResultBase"
        ),
        "swarmauri.http_parts": "swarmauri_base.pop.HttpPartsBase",
        "swarmauri.image_artifacts": (
            "swarmauri_base.image_gens.ImageArtifactBase"
        ),
        "swarmauri.intents": "swarmauri_base.intents.IntentBase",
        "swarmauri.invocation_contexts": (
            "swarmauri_base.invocations.InvocationContextBase"
        ),
        "swarmauri.invocation_requests": (
            "swarmauri_base.invocations.InvocationRequestBase"
        ),
        "swarmauri.invocation_results": (
            "swarmauri_base.invocations.InvocationResultBase"
        ),
        "swarmauri.key_descriptors": "swarmauri_base.crypto.KeyDescriptorBase",
        "swarmauri.key_specs": "swarmauri_base.key_providers.KeySpecBase",
        "swarmauri.key_summaries": "swarmauri_base.crypto.KeySummaryBase",
        "swarmauri.key_summary_pages": (
            "swarmauri_base.crypto.KeySummaryPageBase"
        ),
        "swarmauri.key_version_info": (
            "swarmauri_base.crypto.KeyVersionInfoBase"
        ),
        "swarmauri.live_capabilities": (
            "swarmauri_base.live_models.LiveCapabilitiesBase"
        ),
        "swarmauri.live_configs": "swarmauri_base.live_models.LiveConfigBase",
        "swarmauri.model_capabilities": (
            "swarmauri_base.models.ModelCapabilitiesBase"
        ),
        "swarmauri.model_guardrail_contexts": (
            "swarmauri_base.guardrails.ModelGuardrailContextBase"
        ),
        "swarmauri.model_provider_guardrail_contexts": (
            "swarmauri_base.guardrails.ModelProviderGuardrailContextBase"
        ),
        "swarmauri.multi_recipient_envelopes": (
            "swarmauri_base.mre_crypto.MultiRecipientEnvelopeBase"
        ),
        "swarmauri.node_definitions": (
            "swarmauri_base.workflows.NodeDefinitionBase"
        ),
        "swarmauri.pending_interactions": (
            "swarmauri_base.decisions.PendingInteractionBase"
        ),
        "swarmauri.permission_records": (
            "swarmauri_base.permissions.PermissionBase"
        ),
        "swarmauri.pipeline_guardrail_contexts": (
            "swarmauri_base.guardrails.PipelineGuardrailContextBase"
        ),
        "swarmauri.pop_verify_policies": (
            "swarmauri_base.pop.PoPVerifyPolicyBase"
        ),
        "swarmauri.process_events": (
            "swarmauri_base.processes.ProcessEventBase"
        ),
        "swarmauri.process_handles": (
            "swarmauri_base.processes.ProcessHandleBase"
        ),
        "swarmauri.process_outputs": (
            "swarmauri_base.processes.ProcessOutputBase"
        ),
        "swarmauri.process_requests": (
            "swarmauri_base.processes.ProcessRequestBase"
        ),
        "swarmauri.proposed_tool_calls": (
            "swarmauri_base.tool_llms.ProposedToolCallBase"
        ),
        "swarmauri.recipient_infos": (
            "swarmauri_base.mre_crypto.RecipientInfoBase"
        ),
        "swarmauri.run_checkpoints": (
            "swarmauri_base.run_stores.RunCheckpointBase"
        ),
        "swarmauri.service_bindings": (
            "swarmauri_base.workflows.ServiceBindingBase"
        ),
        "swarmauri.sign_intents": "swarmauri_base.signing.SignIntentBase",
        "swarmauri.signatures": "swarmauri_base.signing.SignatureBase",
        "swarmauri.stored_images": (
            "swarmauri_base.image_stores.StoredImageBase"
        ),
        "swarmauri.subject_refs": (
            "swarmauri_base.evaluator_results.SubjectRefBase"
        ),
        "swarmauri.task_records": "swarmauri_base.tasks.TaskRecordBase",
        "swarmauri.tool_definitions": (
            "swarmauri_base.tools.ToolDefinitionBase"
        ),
        "swarmauri.tool_guardrail_contexts": (
            "swarmauri_base.guardrails.ToolGuardrailContextBase"
        ),
        "swarmauri.tool_step_results": (
            "swarmauri_base.tool_llms.ToolStepResultBase"
        ),
        "swarmauri.tool_steps": "swarmauri_base.tool_llms.ToolStepBase",
        "swarmauri.transport_capabilities": (
            "swarmauri_base.transports.TransportCapabilitiesBase"
        ),
        "swarmauri.verify_intents": "swarmauri_base.signing.VerifyIntentBase",
        "swarmauri.workflow_guardrail_contexts": (
            "swarmauri_base.guardrails.WorkflowGuardrailContextBase"
        ),
        "swarmauri.wrapped_keys": "swarmauri_base.crypto.WrappedKeyBase",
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
