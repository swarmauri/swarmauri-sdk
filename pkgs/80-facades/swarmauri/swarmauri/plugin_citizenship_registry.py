# plugin_citizenship_registry.py

"""
plugin_citizenship_registry.py

Defines the PluginCitizenshipRegistry class responsible for managing plugin
registrations across
first, second, and third-class citizens within the swarmauri framework.
"""

import logging
from importlib.metadata import EntryPoint

# Configure logger
logger = logging.getLogger(__name__)


class PluginCitizenshipRegistry:
    """
    PluginCitizenshipRegistry

    A centralized class to manage the registration and retrieval of plugins
    categorized
    as first, second, or third-class citizens within the swarmauri framework.

    Citizenship Classification:
        - **First-Class Plugins**:
            - Pre-registered and have priority.
            - Mapped under specific namespaces like `swarmauri.agents`.
            - Must implement required interfaces.
        - **Second-Class Plugins**:
            - Community-contributed.
            - Not pre-registered but share the same namespace as first-class
              plugins.
            - Must implement required interfaces.
        - **Third-Class Plugins**:
            - Generic plugins not tied to specific resource kinds.
            - Mapped under `swarmauri.plugins`.
            - Do not require interface validation.

    Mappings:
        - **Resource Path to Module Path**: Each plugin is identified by a
          unique resource path (e.g.,
          `'swarmauri.llms.OpenAIModel'`), which maps to its corresponding
          external module path (e.g.,
          `'external_repo.OpenAIModel'`). This mapping facilitates dynamic
          loading and validation
          of plugins based on their classification and interface requirements.
    """

    # Class variables for registries
    FIRST_CLASS_REGISTRY: dict[str, str] = {
        "swarmauri.verification_results.VerificationResult": (
            "swarmauri_standard.records.provenance.VerificationResult"
        ),
        "swarmauri.verification_policies.VerificationPolicy": (
            "swarmauri_standard.records.provenance.VerificationPolicy"
        ),
        "swarmauri.provenance_capabilities.ProvenanceCapabilities": (
            "swarmauri_standard.records.provenance.ProvenanceCapabilities"
        ),
        "swarmauri.signed_artifacts.SignedArtifact": (
            "swarmauri_standard.records.provenance.SignedArtifact"
        ),
        "swarmauri.provenance_manifests.ProvenanceManifest": (
            "swarmauri_standard.records.provenance.ProvenanceManifest"
        ),
        "swarmauri.artifacts.Artifact": (
            "swarmauri_standard.records.provenance.Artifact"
        ),
        "swarmauri.generation_results.GenerationResult": (
            "swarmauri_modelrecords_default.GenerationResult"
        ),
        "swarmauri.generation_requests.GenerationRequest": (
            "swarmauri_modelrecords_default.GenerationRequest"
        ),
        "swarmauri.embedding_results.EmbeddingResult": (
            "swarmauri_modelrecords_default.EmbeddingResult"
        ),
        "swarmauri.embedding_requests.EmbeddingRequest": (
            "swarmauri_modelrecords_default.EmbeddingRequest"
        ),
        "swarmauri.observations.Observation": (
            "swarmauri_measurementrecords_default.Observation"
        ),
        "swarmauri.confusion_matrices.ConfusionMatrix": (
            "swarmauri_measurementrecords_default.ConfusionMatrix"
        ),
        "swarmauri.measurement_results.MeasurementResult": (
            "swarmauri_measurementrecords_default.MeasurementResult"
        ),
        "swarmauri.holdout_results.HoldoutResult": (
            "swarmauri_experimentrecords_default.HoldoutResult"
        ),
        "swarmauri.experiment_results.ExperimentResult": (
            "swarmauri_experimentrecords_default.ExperimentResult"
        ),
        "swarmauri.experiment_plans.ExperimentPlan": (
            "swarmauri_experimentrecords_default.ExperimentPlan"
        ),
        "swarmauri.benchmark_reports.BenchmarkReport": (
            "swarmauri_benchmarkrecords_default.BenchmarkReport"
        ),
        "swarmauri.benchmark_plans.BenchmarkPlan": (
            "swarmauri_benchmarkrecords_default.BenchmarkPlan"
        ),
        "swarmauri.vault_statuses.VaultStatus": (
            "swarmauri_credentialrecords_default.VaultStatus"
        ),
        "swarmauri.credential_use_results.CredentialUseResult": (
            "swarmauri_credentialrecords_default.CredentialUseResult"
        ),
        "swarmauri.credential_requests.CredentialRequest": (
            "swarmauri_credentialrecords_default.CredentialRequest"
        ),
        "swarmauri.credential_targets.CredentialTarget": (
            "swarmauri_credentialrecords_default.CredentialTarget"
        ),
        "swarmauri.credential_refs.CredentialRef": (
            "swarmauri_credentialrecords_default.CredentialRef"
        ),
        "swarmauri.aead_ciphertexts.AEADCiphertext": (
            "swarmauri_standard.records.crypto.AEADCiphertext"
        ),
        "swarmauri.agent_guardrail_contexts.AgentGuardrailContext": (
            "swarmauri_standard.records.guardrails.AgentGuardrailContext"
        ),
        "swarmauri.authorization_decisions.AuthorizationDecision": (
            "swarmauri_permission_default.AuthorizationDecision"
        ),
        "swarmauri.billing_balance_refs.BalanceRef": (
            "swarmauri_billingrecords_default.BalanceRef"
        ),
        "swarmauri.billing_checkout_intent_refs.CheckoutIntentRef": (
            "swarmauri_billingrecords_default.CheckoutIntentRef"
        ),
        "swarmauri.billing_checkout_requests.CheckoutRequest": (
            "swarmauri_billingrecords_default.CheckoutRequest"
        ),
        "swarmauri.billing_coupon_specs.CouponSpec": (
            "swarmauri_billingrecords_default.CouponSpec"
        ),
        "swarmauri.billing_customer_refs.CustomerRef": (
            "swarmauri_billingrecords_default.CustomerRef"
        ),
        "swarmauri.billing_customer_specs.CustomerSpec": (
            "swarmauri_billingrecords_default.CustomerSpec"
        ),
        "swarmauri.billing_invoice_line_item_specs.InvoiceLineItemSpec": (
            "swarmauri_billingrecords_default.InvoiceLineItemSpec"
        ),
        "swarmauri.billing_invoice_specs.InvoiceSpec": (
            "swarmauri_billingrecords_default.InvoiceSpec"
        ),
        "swarmauri.billing_payment_intent_requests.PaymentIntentRequest": (
            "swarmauri_billingrecords_default.PaymentIntentRequest"
        ),
        "swarmauri.billing_payment_method_refs.PaymentMethodRef": (
            "swarmauri_billingrecords_default.PaymentMethodRef"
        ),
        "swarmauri.billing_payment_method_specs.PaymentMethodSpec": (
            "swarmauri_billingrecords_default.PaymentMethodSpec"
        ),
        "swarmauri.billing_payment_refs.PaymentRef": (
            "swarmauri_billingrecords_default.PaymentRef"
        ),
        "swarmauri.billing_payout_requests.PayoutRequest": (
            "swarmauri_billingrecords_default.PayoutRequest"
        ),
        "swarmauri.billing_price_refs.PriceRef": (
            "swarmauri_billingrecords_default.PriceRef"
        ),
        "swarmauri.billing_price_specs.PriceSpec": (
            "swarmauri_billingrecords_default.PriceSpec"
        ),
        "swarmauri.billing_product_refs.ProductRef": (
            "swarmauri_billingrecords_default.ProductRef"
        ),
        "swarmauri.billing_product_specs.ProductSpec": (
            "swarmauri_billingrecords_default.ProductSpec"
        ),
        "swarmauri.billing_promotion_specs.PromotionSpec": (
            "swarmauri_billingrecords_default.PromotionSpec"
        ),
        "swarmauri.billing_refund_requests.RefundRequest": (
            "swarmauri_billingrecords_default.RefundRequest"
        ),
        "swarmauri.billing_report_requests.ReportRequest": (
            "swarmauri_billingrecords_default.ReportRequest"
        ),
        "swarmauri.billing_split_entry_specs.SplitEntrySpec": (
            "swarmauri_billingrecords_default.SplitEntrySpec"
        ),
        "swarmauri.billing_split_specs.SplitSpec": (
            "swarmauri_billingrecords_default.SplitSpec"
        ),
        "swarmauri.billing_subscription_item_specs.SubscriptionItemSpec": (
            "swarmauri_billingrecords_default.SubscriptionItemSpec"
        ),
        "swarmauri.billing_subscription_specs.SubscriptionSpec": (
            "swarmauri_billingrecords_default.SubscriptionSpec"
        ),
        "swarmauri.billing_transfer_requests.TransferRequest": (
            "swarmauri_billingrecords_default.TransferRequest"
        ),
        "swarmauri.billing_webhook_event_refs.WebhookEventRef": (
            "swarmauri_billingrecords_default.WebhookEventRef"
        ),
        "swarmauri.check_results.CheckResult": (
            "swarmauri_evaluationrecords_default.CheckResult"
        ),
        "swarmauri.cnf_bindings.CnfBinding": (
            "swarmauri_poprecords_default.CnfBinding"
        ),
        "swarmauri.compaction_plans.CompactionPlan": (
            "swarmauri_compactionplan_default.CompactionPlan"
        ),
        "swarmauri.crypto_key_refs.CryptoKeyRef": (
            "swarmauri_standard.records.crypto.CryptoKeyRef"
        ),
        "swarmauri.decision_observations.DecisionObservation": (
            "swarmauri_decisionrecords_default.DecisionObservation"
        ),
        "swarmauri.decisions.Decision": (
            "swarmauri_decisionrecords_default.Decision"
        ),
        "swarmauri.delegated_credentials.DelegatedCredential": (
            "swarmauri_delegationrecords_default.DelegatedCredential"
        ),
        "swarmauri.driver_steps.DriverStep": (
            "swarmauri_executionrecords_default.DriverStep"
        ),
        "swarmauri.edge_authorization_bindings.EdgeAuthorizationBinding": (
            "swarmauri_invocationrecords_default.EdgeAuthorizationBinding"
        ),
        "swarmauri.edge_definitions.EdgeDefinition": (
            "swarmauri_workflowrecords_default.EdgeDefinition"
        ),
        "swarmauri.evaluation_contexts.EvaluationContext": (
            "swarmauri_evaluationrecords_default.EvaluationContext"
        ),
        "swarmauri.evaluation_observations.EvaluationObservation": (
            "swarmauri_evaluationrecords_default.EvaluationObservation"
        ),
        "swarmauri.evaluation_results.EvaluationResult": (
            "swarmauri_evaluationrecords_default.EvaluationResult"
        ),
        "swarmauri.evidence.Evidence": (
            "swarmauri_evaluationrecords_default.Evidence"
        ),
        "swarmauri.execution_capabilities.ExecutionCapabilities": (
            "swarmauri_executionrecords_default.ExecutionCapabilities"
        ),
        "swarmauri.execution_snapshots.ExecutionSnapshot": (
            "swarmauri_executionrecords_default.ExecutionSnapshot"
        ),
        "swarmauri.expectations.Expectation": (
            "swarmauri_evaluationrecords_default.Expectation"
        ),
        "swarmauri.findings.Finding": (
            "swarmauri_evaluationrecords_default.Finding"
        ),
        "swarmauri.geo_bounds.GeoBounds": (
            "swarmauri_georecords_default.GeoBounds"
        ),
        "swarmauri.geo_hits.GeoHit": "swarmauri_georecords_default.GeoHit",
        "swarmauri.geo_points.GeoPoint": (
            "swarmauri_georecords_default.GeoPoint"
        ),
        "swarmauri.geo_records.GeoRecord": (
            "swarmauri_georecords_default.GeoRecord"
        ),
        "swarmauri.grants.Grant": "swarmauri_delegationrecords_default.Grant",
        "swarmauri.graph_definitions.GraphDefinition": (
            "swarmauri_workflowrecords_default.GraphDefinition"
        ),
        "swarmauri.guardrail_contexts.GuardrailContext": (
            "swarmauri_standard.records.guardrails.GuardrailContext"
        ),
        "swarmauri.guardrail_results.GuardrailResult": (
            "swarmauri_standard.records.guardrails.GuardrailResult"
        ),
        "swarmauri.http_parts.HttpParts": (
            "swarmauri_poprecords_default.HttpParts"
        ),
        "swarmauri.image_artifacts.ImageArtifact": (
            "swarmauri_imageartifact_default.ImageArtifact"
        ),
        "swarmauri.intents.Intent": "swarmauri_intent_default.Intent",
        "swarmauri.invocation_contexts.InvocationContext": (
            "swarmauri_invocationrecords_default.InvocationContext"
        ),
        "swarmauri.invocation_requests.InvocationRequest": (
            "swarmauri_invocationrecords_default.InvocationRequest"
        ),
        "swarmauri.invocation_results.InvocationResult": (
            "swarmauri_invocationrecords_default.InvocationResult"
        ),
        "swarmauri.key_descriptors.KeyDescriptor": (
            "swarmauri_standard.records.crypto.KeyDescriptor"
        ),
        "swarmauri.key_specs.KeySpec": "swarmauri_keyspec_default.KeySpec",
        "swarmauri.key_summaries.KeySummary": (
            "swarmauri_standard.records.crypto.KeySummary"
        ),
        "swarmauri.key_summary_pages.KeySummaryPage": (
            "swarmauri_standard.records.crypto.KeySummaryPage"
        ),
        "swarmauri.key_version_info.KeyVersionInfo": (
            "swarmauri_standard.records.crypto.KeyVersionInfo"
        ),
        "swarmauri.live_capabilities.LiveCapabilities": (
            "swarmauri_livecapabilities_default.LiveCapabilities"
        ),
        "swarmauri.live_configs.LiveConfig": (
            "swarmauri_liveconfig_default.LiveConfig"
        ),
        "swarmauri.model_capabilities.ModelCapabilities": (
            "swarmauri_modelcapabilities_default.ModelCapabilities"
        ),
        "swarmauri.model_guardrail_contexts.ModelGuardrailContext": (
            "swarmauri_standard.records.guardrails.ModelGuardrailContext"
        ),
        (
            "swarmauri."
            "model_provider_guardrail_contexts.ModelProviderGuardrailContext"
        ): (
            "swarmauri_standard.records.guardrails.ModelProviderGuardrailContext"
        ),
        "swarmauri.multi_recipient_envelopes.MultiRecipientEnvelope": (
            "swarmauri_mrerecords_default.MultiRecipientEnvelope"
        ),
        "swarmauri.node_definitions.NodeDefinition": (
            "swarmauri_workflowrecords_default.NodeDefinition"
        ),
        "swarmauri.pending_interactions.PendingInteraction": (
            "swarmauri_decisionrecords_default.PendingInteraction"
        ),
        "swarmauri.permission_records.Permission": (
            "swarmauri_permission_default.Permission"
        ),
        "swarmauri.pipeline_guardrail_contexts.PipelineGuardrailContext": (
            "swarmauri_standard.records.guardrails.PipelineGuardrailContext"
        ),
        "swarmauri.pop_verify_policies.PoPVerifyPolicy": (
            "swarmauri_poprecords_default.PoPVerifyPolicy"
        ),
        "swarmauri.process_events.ProcessEvent": (
            "swarmauri_processrecords_default.ProcessEvent"
        ),
        "swarmauri.process_handles.ProcessHandle": (
            "swarmauri_processrecords_default.ProcessHandle"
        ),
        "swarmauri.process_outputs.ProcessOutput": (
            "swarmauri_processrecords_default.ProcessOutput"
        ),
        "swarmauri.process_requests.ProcessRequest": (
            "swarmauri_processrecords_default.ProcessRequest"
        ),
        "swarmauri.proposed_tool_calls.ProposedToolCall": (
            "swarmauri_toolstep_default.ProposedToolCall"
        ),
        "swarmauri.recipient_infos.RecipientInfo": (
            "swarmauri_mrerecords_default.RecipientInfo"
        ),
        "swarmauri.run_checkpoints.RunCheckpoint": (
            "swarmauri_runcheckpoint_default.RunCheckpoint"
        ),
        "swarmauri.service_bindings.ServiceBinding": (
            "swarmauri_workflowrecords_default.ServiceBinding"
        ),
        "swarmauri.sign_intents.SignIntent": (
            "swarmauri_standard.records.signing.SignIntent"
        ),
        "swarmauri.signatures.Signature": (
            "swarmauri_standard.records.signing.Signature"
        ),
        "swarmauri.stored_images.StoredImage": (
            "swarmauri_storedimage_default.StoredImage"
        ),
        "swarmauri.subject_refs.SubjectRef": (
            "swarmauri_evaluationrecords_default.SubjectRef"
        ),
        "swarmauri.task_records.TaskRecord": (
            "swarmauri_taskrecord_default.TaskRecord"
        ),
        "swarmauri.tool_definitions.ToolDefinition": (
            "swarmauri_tooldefinition_default.ToolDefinition"
        ),
        "swarmauri.tool_guardrail_contexts.ToolGuardrailContext": (
            "swarmauri_standard.records.guardrails.ToolGuardrailContext"
        ),
        "swarmauri.tool_step_results.ToolStepResult": (
            "swarmauri_toolstep_default.ToolStepResult"
        ),
        "swarmauri.tool_steps.ToolStep": "swarmauri_toolstep_default.ToolStep",
        "swarmauri.transport_capabilities.TransportCapabilities": (
            "swarmauri_transportcapabilities_default.TransportCapabilities"
        ),
        "swarmauri.verify_intents.VerifyIntent": (
            "swarmauri_standard.records.signing.VerifyIntent"
        ),
        "swarmauri.workflow_guardrail_contexts.WorkflowGuardrailContext": (
            "swarmauri_standard.records.guardrails.WorkflowGuardrailContext"
        ),
        "swarmauri.wrapped_keys.WrappedKey": (
            "swarmauri_standard.records.crypto.WrappedKey"
        ),
        "swarmauri.tools.VerifyContentTool": (
            "swarmauri_tool_verifycontent.VerifyContentTool"
        ),
        "swarmauri.tools.SignContentTool": (
            "swarmauri_tool_signcontent.SignContentTool"
        ),
        "swarmauri.tools.InspectContentTool": (
            "swarmauri_tool_inspectcontent.InspectContentTool"
        ),
        "swarmauri.authenticators.TbaAuthenticator": (
            "swarmauri_authenticator_tba.TbaAuthenticator"
        ),
        "swarmauri.credential_brokers.GSvaultCredentialBroker": (
            "swarmauri_credentialbroker_gsvault.GSvaultCredentialBroker"
        ),
        "swarmauri.credential_providers.GSvaultCredentialProvider": (
            "swarmauri_credentialprovider_gsvault.GSvaultCredentialProvider"
        ),
        "swarmauri.cryptos.CryptwalkCrypto": (
            "swarmauri_crypto_cryptwalk.CryptwalkCrypto"
        ),
        "swarmauri.key_providers.CryptwalkKeyProvider": (
            "swarmauri_keyprovider_cryptwalk.CryptwalkKeyProvider"
        ),
        "swarmauri.signings.CryptwalkSigning": (
            "swarmauri_signing_cryptwalk.CryptwalkSigning"
        ),
        "swarmauri.vaults.GSvaultVault": (
            "swarmauri_vault_gsvault.GSvaultVault"
        ),
        "swarmauri.toolkits.GSvaultToolkit": (
            "swarmauri_toolkit_gsvault.GSvaultToolkit"
        ),
        "swarmauri.tools.VaultLoginTool": (
            "swarmauri_toolkit_gsvault.tools.VaultLoginTool"
        ),
        "swarmauri.tools.VaultLogoutTool": (
            "swarmauri_toolkit_gsvault.tools.VaultLogoutTool"
        ),
        "swarmauri.tools.VaultAuthenticateTool": (
            "swarmauri_toolkit_gsvault.tools.VaultAuthenticateTool"
        ),
        "swarmauri.tools.VaultBrowserLoginTool": (
            "swarmauri_toolkit_gsvault.tools.VaultBrowserLoginTool"
        ),
        "swarmauri.tools.VaultSSHTool": (
            "swarmauri_toolkit_gsvault.tools.VaultSSHTool"
        ),
        "swarmauri.tools.VaultSignTool": (
            "swarmauri_toolkit_gsvault.tools.VaultSignTool"
        ),
        "swarmauri.tools.VaultAuthorizedRequestTool": (
            "swarmauri_toolkit_gsvault.tools.VaultAuthorizedRequestTool"
        ),
        "swarmauri.tools.VaultSessionTool": (
            "swarmauri_toolkit_gsvault.tools.VaultSessionTool"
        ),
        "swarmauri.tools.VaultStatusTool": (
            "swarmauri_toolkit_gsvault.tools.VaultStatusTool"
        ),
        "swarmauri.executions.DefaultExecutionController": (
            "swarmauri_execution_default.DefaultExecutionController"
        ),
        "swarmauri.tasks.DefaultTaskManager": (
            "swarmauri_taskmanager_default.DefaultTaskManager"
        ),
        "swarmauri.task_stores.SqliteTaskStore": (
            "swarmauri_taskstore_sqlite.SqliteTaskStore"
        ),
        "swarmauri.permissions.ExplicitPermissionPolicy": (
            "swarmauri_permission_explicit.ExplicitPermissionPolicy"
        ),
        "swarmauri.delegations.AttenuatingDelegationService": (
            "swarmauri_delegation_attenuating.AttenuatingDelegationService"
        ),
        "swarmauri.grant_stores.SqliteGrantStore": (
            "swarmauri_grantstore_sqlite.SqliteGrantStore"
        ),
        "swarmauri.agents.ExecutionAgent": (
            "swarmauri_agent_execution.ExecutionAgent"
        ),
        "swarmauri.agents.SupervisorAgent": (
            "swarmauri_agent_supervisor.SupervisorAgent"
        ),
        "swarmauri.decision_providers.RuleDecisionProvider": (
            "swarmauri_decisionprovider_rule.RuleDecisionProvider"
        ),
        "swarmauri.decision_providers.LLMDecisionProvider": (
            "swarmauri_decisionprovider_llm.LLMDecisionProvider"
        ),
        "swarmauri.decision_providers.CompositeDecisionProvider": (
            "swarmauri_decisionprovider_composite.CompositeDecisionProvider"
        ),
        "swarmauri.intent_resolvers.RuleIntentResolver": (
            "swarmauri_intentresolver_rule.RuleIntentResolver"
        ),
        "swarmauri.intent_resolvers.LLMIntentResolver": (
            "swarmauri_intentresolver_llm.LLMIntentResolver"
        ),
        "swarmauri.invocations.IntentInvoker": (
            "swarmauri_invoker_intent.IntentInvoker"
        ),
        "swarmauri.skills.TaskManagementSkill": (
            "swarmauri_skill_task_management.TaskManagementSkill"
        ),
        "swarmauri.skills.TaskDecompositionSkill": (
            "swarmauri_skill_task_decomposition.TaskDecompositionSkill"
        ),
        "swarmauri.skills.AgentCoordinationSkill": (
            "swarmauri_skill_agent_coordination.AgentCoordinationSkill"
        ),
        "swarmauri.skills.DelegationSkill": (
            "swarmauri_skill_delegation.DelegationSkill"
        ),
        "swarmauri.skills.ExecutionMonitoringSkill": (
            "swarmauri_skill_execution_monitoring.ExecutionMonitoringSkill"
        ),
        "swarmauri.skills.HumanInteractionSkill": (
            "swarmauri_skill_human_interaction.HumanInteractionSkill"
        ),
        "swarmauri.skills.ReplanningSkill": (
            "swarmauri_skill_replanning.ReplanningSkill"
        ),
        "swarmauri.invocations.DelegatedInvoker": (
            "swarmauri_invoker_delegated.DelegatedInvoker"
        ),
        "swarmauri.invocations.DirectInvoker": (
            "swarmauri_invoker_direct.DirectInvoker"
        ),
        "swarmauri.invocations.EventInvoker": (
            "swarmauri_invoker_event.EventInvoker"
        ),
        "swarmauri.invocations.SessionInvoker": (
            "swarmauri_invoker_session.SessionInvoker"
        ),
        "swarmauri.invocations.TaskInvoker": (
            "swarmauri_invoker_task.TaskInvoker"
        ),
        "swarmauri.invocations.ToolInvoker": (
            "swarmauri_invoker_tool.ToolInvoker"
        ),
        "swarmauri.invocations.WorkflowInvoker": (
            "swarmauri_invoker_workflow.WorkflowInvoker"
        ),
        "swarmauri.invocations.DefaultInvoker": (
            "swarmauri_invoker_default.DefaultInvoker"
        ),
        "swarmauri.workflows.DocumentAssistantWorkflow": (
            "swarmauri_workflow_documentassistant.DocumentAssistantWorkflow"
        ),
        "swarmauri.workflows.DelegatedResearchWorkflow": (
            "swarmauri_workflow_delegatedresearch.DelegatedResearchWorkflow"
        ),
        "swarmauri.authority_strategies.BrokerAuthorityStrategy": (
            "swarmauri_authoritystrategy_broker.BrokerAuthorityStrategy"
        ),
        "swarmauri.schema_converters.ToolSchemaConverter": (
            "swarmauri_schemaconverter_tool.ToolSchemaConverter"
        ),
        "swarmauri.schema_converters.ChatCompletionsSchemaConverter": (
            "swarmauri_schemaconverter_chatcompletions."
            "ChatCompletionsSchemaConverter"
        ),
        "swarmauri.authority_strategies.DelegatedAuthorityStrategy": (
            "swarmauri_authoritystrategy_delegated.DelegatedAuthorityStrategy"
        ),
        "swarmauri.authority_strategies.WorkloadAuthorityStrategy": (
            "swarmauri_authoritystrategy_workload.WorkloadAuthorityStrategy"
        ),
        "swarmauri.execution_drivers.AgentRunnerExecutionDriver": (
            "swarmauri_agent_runner.AgentRunnerExecutionDriver"
        ),
        "swarmauri.execution_drivers.StateDrivenExecutionDriver": (
            "swarmauri_workflow_statedriven.StateDrivenExecutionDriver"
        ),
        "swarmauri.agents.PackageMaintenanceAgent": (
            "swarmauri_agent_package_maintenance.PackageMaintenanceAgent"
        ),
        "swarmauri.tools.RunPackageChecks": (
            "swarmauri_tool_runpackagechecks.RunPackageChecks"
        ),
        "swarmauri.tools.UnregisterRuntimeTool": (
            "swarmauri_tool_unregisterruntimetool.UnregisterRuntimeTool"
        ),
        "swarmauri.tools.ReplaceRuntimeTool": (
            "swarmauri_tool_replaceruntimetool.ReplaceRuntimeTool"
        ),
        "swarmauri.tools.ListRuntimeTools": (
            "swarmauri_tool_listruntimetools.ListRuntimeTools"
        ),
        "swarmauri.tools.InspectRuntimeTool": (
            "swarmauri_tool_inspectruntimetool.InspectRuntimeTool"
        ),
        "swarmauri.tools.RegisterRuntimeTool": (
            "swarmauri_tool_registerruntimetool.RegisterRuntimeTool"
        ),
        "swarmauri.toolkits.SkillsetToolkit": (
            "swarmauri_toolkit_skillset.SkillsetToolkit"
        ),
        "swarmauri.tools.ReadSkillResource": (
            "swarmauri_tool_readskillresource.ReadSkillResource"
        ),
        "swarmauri.tools.ActivateSkill": (
            "swarmauri_tool_activateskill.ActivateSkill"
        ),
        "swarmauri.tools.InspectSkill": (
            "swarmauri_tool_inspectskill.InspectSkill"
        ),
        "swarmauri.tools.ListSkills": "swarmauri_tool_listskills.ListSkills",
        "swarmauri.tools.CancelProcessTool": (
            "swarmauri_tool_cancelprocess.CancelProcessTool"
        ),
        "swarmauri.tools.WriteStdinTool": (
            "swarmauri_tool_writestdin.WriteStdinTool"
        ),
        "swarmauri.tools.ReadProcessOutputTool": (
            "swarmauri_tool_readprocessoutput.ReadProcessOutputTool"
        ),
        "swarmauri.tools.RunBashScriptTool": (
            "swarmauri_tool_runbashscript.RunBashScriptTool"
        ),
        "swarmauri.tools.RunCommandTool": (
            "swarmauri_tool_runcommand.RunCommandTool"
        ),
        "swarmauri.messages.AnswerMessage": (
            "swarmauri_standard.messages.AnswerMessage"
        ),
        "swarmauri.messages.QuestionMessage": (
            "swarmauri_standard.messages.QuestionMessage"
        ),
        "swarmauri.tools.AskUserTool": "swarmauri_tool_askuser.AskUserTool",
        "swarmauri.skills.DummyFileSystemSkill": (
            "swarmauri_skill_dummy_filesystem.DummyFileSystemSkill"
        ),
        "swarmauri.skills.ImageGenerationSkill": (
            "swarmauri_skill_image_generation.ImageGenerationSkill"
        ),
        "swarmauri.skills.ImageVerificationSkill": (
            "swarmauri_skill_image_verification.ImageVerificationSkill"
        ),
        "swarmauri.skills.ImageSigningSkill": (
            "swarmauri_skill_image_signing.ImageSigningSkill"
        ),
        "swarmauri.skills.DummyLocalSkill": (
            "swarmauri_skill_dummy_local.DummyLocalSkill"
        ),
        "swarmauri.skills.FileSystemSkill": (
            "swarmauri_skill_filesystem.FileSystemSkill"
        ),
        "swarmauri.skills.LocalSkill": "swarmauri_skill_local.LocalSkill",
        "swarmauri.provenance.C2paProvenance": (
            "swarmauri_provenance_c2pa.C2paProvenance"
        ),
        "swarmauri.provenance.InTotoProvenance": (
            "swarmauri_provenance_intoto.InTotoProvenance"
        ),
        "swarmauri.provenance.JwsProvenance": (
            "swarmauri_provenance_jws.JwsProvenance"
        ),
        "swarmauri.provenance.SlsaProvenance": (
            "swarmauri_provenance_slsa.SlsaProvenance"
        ),
        "swarmauri.provenance.SolidProvenance": (
            "swarmauri_provenance_solid.SolidProvenance"
        ),
        "swarmauri.provenance.VcProvenance": (
            "swarmauri_provenance_vc.VcProvenance"
        ),
        "swarmauri.provenance.W3cProvenance": (
            "swarmauri_provenance_w3c.W3cProvenance"
        ),
        "swarmauri.signings.Ed25519EnvelopeSigner": (
            "swarmauri_signing_ed25519.Ed25519EnvelopeSigner"
        ),
        "swarmauri.signings.PgpEnvelopeSigner": (
            "swarmauri_signing_pgp.PgpEnvelopeSigner"
        ),
        "swarmauri.signings.Secp256k1EnvelopeSigner": (
            "swarmauri_signing_secp256k1.Secp256k1EnvelopeSigner"
        ),
        "swarmauri.signings.HmacEnvelopeSigner": (
            "swarmauri_signing_hmac.HmacEnvelopeSigner"
        ),
        "swarmauri.signings.EcdsaEnvelopeSigner": (
            "swarmauri_signing_ecdsa.EcdsaEnvelopeSigner"
        ),
        "swarmauri.signings.RSAEnvelopeSigner": (
            "swarmauri_signing_rsa.RSAEnvelopeSigner"
        ),
        "swarmauri.signings.SshEnvelopeSigner": (
            "swarmauri_signing_ssh.SshEnvelopeSigner"
        ),
        "swarmauri.signings.JwsSignerVerifier": (
            "swarmauri_signing_jws.JwsSignerVerifier"
        ),
        "swarmauri.similarities.GzipSimilarity": (
            "swarmauri_similarity_gzip.GzipSimilarity"
        ),
        "swarmauri.cipher_suites.JwaCipherSuite": (
            "swarmauri_cipher_suite_jwa.JwaCipherSuite"
        ),
        "swarmauri.cipher_suites.CoseCipherSuite": (
            "swarmauri_cipher_suite_cose.CoseCipherSuite"
        ),
        "swarmauri.cipher_suites.FipsCipherSuite": (
            "swarmauri_cipher_suite_fips1403.FipsCipherSuite"
        ),
        "swarmauri.cipher_suites.Tls13CipherSuite": (
            "swarmauri_cipher_suite_tls13.Tls13CipherSuite"
        ),
        "swarmauri.cipher_suites.WebAuthnCipherSuite": (
            "swarmauri_cipher_suite_webauthn.WebAuthnCipherSuite"
        ),
        "swarmauri.cipher_suites.SigstoreCipherSuite": (
            "swarmauri_cipher_suite_sigstore.SigstoreCipherSuite"
        ),
        "swarmauri.cipher_suites.SshCipherSuite": (
            "swarmauri_cipher_suite_ssh.SshCipherSuite"
        ),
        "swarmauri.cipher_suites.IpsecCipherSuite": (
            "swarmauri_cipher_suite_ipsec.IpsecCipherSuite"
        ),
        "swarmauri.cipher_suites.CadesCipherSuite": (
            "swarmauri_cipher_suite_cades.CadesCipherSuite"
        ),
        "swarmauri.cipher_suites.XadesCipherSuite": (
            "swarmauri_cipher_suite_xades.XadesCipherSuite"
        ),
        "swarmauri.cipher_suites.PadesCipherSuite": (
            "swarmauri_cipher_suite_pades.PadesCipherSuite"
        ),
        "swarmauri.cipher_suites.Cnsa20CipherSuite": (
            "swarmauri_cipher_suite_cnsa20.Cnsa20CipherSuite"
        ),
        "swarmauri.tokens.JWTTokenService": (
            "swarmauri_tokens_jwt.JWTTokenService"
        ),
        "swarmauri.tokens.SshSigTokenService": (
            "swarmauri_tokens_sshsig.SshSigTokenService"
        ),
        "swarmauri.tokens.SshCertTokenService": (
            "swarmauri_tokens_sshcert.SshCertTokenService"
        ),
        "swarmauri.tokens.IntrospectionTokenService": (
            "swarmauri_tokens_introspection.IntrospectionTokenService"
        ),
        "swarmauri.tokens.PasetoV4TokenService": (
            "swarmauri_tokens_paseto_v4.PasetoV4TokenService"
        ),
        "swarmauri.tokens.CompositeTokenService": (
            "swarmauri_tokens_composite.CompositeTokenService"
        ),
        "swarmauri.tokens.RemoteOIDCTokenService": (
            "swarmauri_tokens_remoteoidc.RemoteOIDCTokenService"
        ),
        "swarmauri.tokens.DPoPBoundJWTTokenService": (
            "swarmauri_tokens_dpopboundjwt.DPoPBoundJWTTokenService"
        ),
        "swarmauri.tokens.RotatingJWTTokenService": (
            "swarmauri_tokens_rotatingjwt.RotatingJWTTokenService"
        ),
        "swarmauri.tokens.TlsBoundJWTTokenService": (
            "swarmauri_tokens_tlsboundjwt.TlsBoundJWTTokenService"
        ),
        "swarmauri.auth_idp.AppleOAuth20Login": (
            "swarmauri_auth_idp_apple.AppleOAuth20Login"
        ),
        "swarmauri.auth_idp.AppleOAuth21Login": (
            "swarmauri_auth_idp_apple.AppleOAuth21Login"
        ),
        "swarmauri.auth_idp.AppleOIDC10Login": (
            "swarmauri_auth_idp_apple.AppleOIDC10Login"
        ),
        "swarmauri.auth_idp.AppleOAuth20AppClient": (
            "swarmauri_auth_idp_apple.AppleOAuth20AppClient"
        ),
        "swarmauri.auth_idp.AppleOAuth21AppClient": (
            "swarmauri_auth_idp_apple.AppleOAuth21AppClient"
        ),
        "swarmauri.auth_idp.AppleOIDC10AppClient": (
            "swarmauri_auth_idp_apple.AppleOIDC10AppClient"
        ),
        "swarmauri.auth_idp.AwsOAuth20Login": (
            "swarmauri_auth_idp_aws.AwsOAuth20Login"
        ),
        "swarmauri.auth_idp.AwsOAuth21Login": (
            "swarmauri_auth_idp_aws.AwsOAuth21Login"
        ),
        ###
        # key providers
        ###
        "swarmauri.key_providers.InMemoryKeyProvider": (
            "swarmauri_standard.key_providers.InMemoryKeyProvider"
        ),
        "swarmauri.metrics.HaversineMetric": (
            "swarmauri_metric_haversine.HaversineMetric"
        ),
        "swarmauri.geo_stores.MemoryGeoStore": (
            "swarmauri_geostore_memory.MemoryGeoStore"
        ),
        "swarmauri.image_stores.MemoryImageStore": (
            "swarmauri_imagestore_memory.MemoryImageStore"
        ),
        "swarmauri.image_stores.FilesystemImageStore": (
            "swarmauri_imagestore_filesystem.FilesystemImageStore"
        ),
        "swarmauri.metrics.WGS84GeodesicMetric": (
            "swarmauri_metric_wgs84.WGS84GeodesicMetric"
        ),
        "swarmauri.metrics.AngularMetric": (
            "swarmauri_metric_angular.AngularMetric"
        ),
        "swarmauri.metrics.HausdorffMetric": (
            "swarmauri_metric_hausdorff.HausdorffMetric"
        ),
        "swarmauri.metrics.DiscreteFrechetMetric": (
            "swarmauri_metric_discrete_frechet.DiscreteFrechetMetric"
        ),
        "swarmauri.geo_stores.SqliteGeoStore": (
            "swarmauri_geostore_sqlite.SqliteGeoStore"
        ),
        "swarmauri.geo_stores.PostgisGeoStore": (
            "swarmauri_geostore_postgis.PostgisGeoStore"
        ),
        "swarmauri.embeddings.WorkspaceEmbedding": (
            "swarmauri_embedding_workspace.WorkspaceEmbedding"
        ),
        "swarmauri.vector_stores.WorkspaceVectorStore": (
            "swarmauri_vectorstore_workspace.WorkspaceVectorStore"
        ),
        "swarmauri.run_stores.SqliteRunStore": (
            "swarmauri_runstore_sqlite.SqliteRunStore"
        ),
        "swarmauri.storage_adapters.MemoryStorageAdapter": (
            "swarmauri_storage_memory.MemoryStorageAdapter"
        ),
        "swarmauri.storage_adapters.S3OverSftpStorageAdapter": (
            "swarmauri_storage_s3_over_sftp.S3OverSftpStorageAdapter"
        ),
        "swarmauri.storage_adapters.WebDAVStorageAdapter": (
            "swarmauri_storage_webdav.WebDAVStorageAdapter"
        ),
        "swarmauri.agents.ExampleAgent": "swm_example_package.ExampleAgent",
        "swarmauri.agents.QAAgent": "swarmauri_agent_qa.QAAgent",
        "swarmauri.agents.RagAgent": "swarmauri_agent_rag.RagAgent",
        "swarmauri.agents.SkillAgent": "swarmauri_agent_skill.SkillAgent",
        "swarmauri.agents.TextToSpeechAgent": (
            "swarmauri_agent_texttospeech.TextToSpeechAgent"
        ),
        "swarmauri.agents.CompactingAgent": (
            "swarmauri_agent_compacting.CompactingAgent"
        ),
        "swarmauri.agents.SimpleConversationAgent": (
            "swarmauri_agent_simpleconversation.SimpleConversationAgent"
        ),
        "swarmauri.agents.ToolAgent": "swarmauri_agent_tool.ToolAgent",
        "swarmauri.chains.CallableChain": (
            "swarmauri_chain_callable.CallableChain"
        ),
        "swarmauri.chains.ChainStep": "swarmauri_chain_chainstep.ChainStep",
        "swarmauri.chains.ContextChain": (
            "swarmauri_chain_context.ContextChain"
        ),
        "swarmauri.chains.PromptContextChain": (
            "swarmauri_chain_promptcontext.PromptContextChain"
        ),
        "swarmauri.chunkers.DelimiterBasedChunker": (
            "swarmauri_chunker_delimiterbased.DelimiterBasedChunker"
        ),
        "swarmauri.chunkers.FixedLengthChunker": (
            "swarmauri_chunker_fixedlength.FixedLengthChunker"
        ),
        "swarmauri.chunkers.MdSnippetChunker": (
            "swarmauri_chunker_mdsnippet.MdSnippetChunker"
        ),
        "swarmauri.chunkers.SentenceChunker": (
            "swarmauri_chunker_sentence.SentenceChunker"
        ),
        "swarmauri.chunkers.SlidingWindowChunker": (
            "swarmauri_chunker_slidingwindow.SlidingWindowChunker"
        ),
        "swarmauri.conversations.CompactingConversation": (
            "swarmauri_conversation_compacting.CompactingConversation"
        ),
        "swarmauri.conversations.Conversation": (
            "swarmauri_standard.conversations.Conversation"
        ),
        "swarmauri.conversations.MaxSizeConversation": (
            "swarmauri_standard.conversations.MaxSizeConversation"
        ),
        "swarmauri.conversations.MaxSystemContextConversation": (
            "swarmauri_standard.conversations.MaxSystemContextConversation"
        ),
        "swarmauri.conversations.SessionCacheConversation": (
            "swarmauri_standard.conversations.SessionCacheConversation"
        ),
        "swarmauri.dataconnectors.GoogleDriveDataConnector": (
            "swarmauri_dataconnector_googledrive.GoogleDriveDataConnector"
        ),
        ###
        # decorators
        ###
        "swarmauri.decorators.maybe_async": "swarmauri.decorators.maybe_async",
        "swarmauri.decorators.tool_decorator": (
            "swarmauri.decorators.tool_decorator"
        ),
        "swarmauri.decorators.retry_on_status_codes": (
            "swarmauri.decorators.retry_on_status_codes"
        ),
        "swarmauri.decorators.deprecate": "swarmauri.decorators.deprecate",
        ###
        # documents
        ###
        "swarmauri.documents.Document": (
            "swarmauri_document_default.Document"
        ),
        ###
        # embeddings
        ###
        "swarmauri.embeddings.CohereEmbedding": (
            "swarmauri_embedding_cohere.CohereEmbedding"
        ),
        "swarmauri.embeddings.GeminiEmbedding": (
            "swarmauri_embedding_gemini.GeminiEmbedding"
        ),
        "swarmauri.embeddings.MistralEmbedding": (
            "swarmauri_embedding_mistral.MistralEmbedding"
        ),
        # "swarmauri.embeddings.NmfEmbedding":
        # "swarmauri_standard.embeddings.NmfEmbedding",
        "swarmauri.embeddings.OpenAIEmbedding": (
            "swarmauri_embedding_openai.OpenAIEmbedding"
        ),
        "swarmauri.embeddings.TfidfEmbedding": (
            "swarmauri_embedding_local_tfidf.TfidfEmbedding"
        ),
        "swarmauri.embeddings.VoyageEmbedding": (
            "swarmauri_embedding_voyage.VoyageEmbedding"
        ),
        "swarmauri.exceptions.IndexErrorWithContext": (
            "swarmauri_standard.exceptions.IndexErrorWithContext"
        ),
        "swarmauri.factories.AgentFactory": (
            "swarmauri_standard.factories.AgentFactory"
        ),
        "swarmauri.factories.Factory": "swarmauri_standard.factories.Factory",
        "swarmauri.image_gens.BlackForestImgGenModel": (
            "swarmauri_imagegen_blackforest.BlackForestImgGenModel"
        ),
        "swarmauri.image_gens.DeepInfraImgGenModel": (
            "swarmauri_imagegen_deepinfra.DeepInfraImgGenModel"
        ),
        "swarmauri.image_gens.FalAIImgGenModel": (
            "swarmauri_imagegen_falai.FalAIImgGenModel"
        ),
        "swarmauri.image_gens.HyperbolicImgGenModel": (
            "swarmauri_imagegen_hyperbolic.HyperbolicImgGenModel"
        ),
        "swarmauri.image_gens.OpenAIImgGenModel": (
            "swarmauri_imagegen_openai.OpenAIImgGenModel"
        ),
        ###
        # LLMS
        ##
        ###
        # Tool LLMS
        ###
        "swarmauri.llms.LLM": ("swarmauri_llm_default.LLM"),
        "swarmauri.tool_llms.ToolLLM": "swarmauri_toolllm_default.ToolLLM",
        "swarmauri.stt.WhisperLargeSTT": (
            "swarmauri_stt_whisperlarge.WhisperLargeSTT"
        ),
        "swarmauri.stt.GroqSTT": "swarmauri_stt_groq.GroqSTT",
        "swarmauri.stt.OpenaiSTT": "swarmauri_stt_openai.OpenaiSTT",
        "swarmauri.tts.HyperbolicTTS": (
            "swarmauri_tts_hyperbolic.HyperbolicTTS"
        ),
        "swarmauri.tts.ElevenLabsDialogueTTS": (
            "swarmauri_tts_elevenlabs_dialogue.ElevenLabsDialogueTTS"
        ),
        "swarmauri.tts.DeepInfraKokoroTTS": (
            "swarmauri_tts_deepinfra_kokoro.DeepInfraKokoroTTS"
        ),
        "swarmauri.tts.DeepInfraQwen3TTS": (
            "swarmauri_tts_deepinfra_qwen3.DeepInfraQwen3TTS"
        ),
        "swarmauri.tts.DeepInfraQwen3VoiceDesignTTS": (
            "swarmauri_tts_deepinfra_qwen3_voicedesign.DeepInfraQwen3Vo"
            "iceDesignTTS"
        ),
        "swarmauri.tts.PollyTTS": "swarmauri_tts_polly.PollyTTS",
        "swarmauri.tts.AzureTTS": "swarmauri_tts_azure.AzureTTS",
        "swarmauri.tts.CartesiaTTS": "swarmauri_tts_cartesia.CartesiaTTS",
        "swarmauri.tts.ElevenLabsTTS": (
            "swarmauri_tts_elevenlabs.ElevenLabsTTS"
        ),
        "swarmauri.tts.DeepgramTTS": "swarmauri_tts_deepgram.DeepgramTTS",
        "swarmauri.tts.GeminiDialogueTTS": (
            "swarmauri_tts_gemini_dialogue.GeminiDialogueTTS"
        ),
        "swarmauri.tts.GeminiTTS": "swarmauri_tts_gemini.GeminiTTS",
        # OpenAI speech is provided by the standalone first-class plugin.
        "swarmauri.tts.OpenaiTTS": "swarmauri_tts_openai.OpenaiTTS",
        "swarmauri.tts.DeepInfraTTS": "swarmauri_tts_deepinfra.DeepInfraTTS",
        "swarmauri.tts.TogetherTTS": "swarmauri_tts_together.TogetherTTS",
        # Deprecated import compatibility; constructors explain migration.
        "swarmauri.tts.PlayHTModel": (
            "swarmauri_tts_playht_retired.PlayHTModel"
        ),
        "swarmauri.tts.PlayhtTTS": "swarmauri_tts_playht_retired.PlayhtTTS",
        "swarmauri.vlms.OpenAIVLM": "swarmauri_llm_openai.OpenAIVLM",
        "swarmauri.vlms.GeminiVLM": "swarmauri_llm_gemini.GeminiVLM",
        "swarmauri.vlms.AnthropicVLM": "swarmauri_llm_anthropic.AnthropicVLM",
        "swarmauri.vlms.MistralVLM": "swarmauri_llm_mistral.MistralVLM",
        "swarmauri.vlms.FalVLM": "swarmauri_llm_falai.FalVLM",
        "swarmauri.vlms.GroqVLM": "swarmauri_llm_groq.GroqVLM",
        "swarmauri.vlms.HyperbolicVLM": (
            "swarmauri_llm_hyperbolic.HyperbolicVLM"
        ),
        "swarmauri.measurements.CompletenessMeasurement": (
            "swarmauri_measurement_completeness.CompletenessMeasurement"
        ),
        "swarmauri.measurements.DistinctivenessMeasurement": (
            "swarmauri_measurement_distinctiveness.DistinctivenessMeasurement"
        ),
        "swarmauri.measurements.FirstImpressionMeasurement": (
            "swarmauri_measurement_firstimpression.FirstImpressionMeasurement"
        ),
        "swarmauri.distributions.BernoulliDistribution": (
            "swarmauri_distribution_bernoulli.BernoulliDistribution"
        ),
        "swarmauri.distributions.CategoricalDistribution": (
            "swarmauri_distribution_categorical.CategoricalDistribution"
        ),
        "swarmauri.distributions.EmpiricalDistribution": (
            "swarmauri_distribution_empirical.EmpiricalDistribution"
        ),
        "swarmauri.distributions.MixtureDistribution": (
            "swarmauri_distribution_mixture.MixtureDistribution"
        ),
        "swarmauri.measurements.ShannonEntropyMeasurement": (
            "swarmauri_measurement_shannonentropy.ShannonEntropyMeasurement"
        ),
        "swarmauri.measurements.ConditionalEntropyMeasurement": (
            "swarmauri_measurement_conditionalentropy"
            ".ConditionalEntropyMeasurement"
        ),
        "swarmauri.measurements.InformationGainMeasurement": (
            "swarmauri_measurement_informationgain.InformationGainMeasurement"
        ),
        "swarmauri.divergences.JensenShannonDivergence": (
            "swarmauri_divergence_jensen_shannon.JensenShannonDivergence"
        ),
        "swarmauri.metrics.NormalizedHammingMetric": (
            "swarmauri_metric_normalizedhamming.NormalizedHammingMetric"
        ),
        "swarmauri.metrics.JensenShannonMetric": (
            "swarmauri_metric_jensenshannon.JensenShannonMetric"
        ),
        "swarmauri.similarities.SimpleMatchingSimilarity": (
            "swarmauri_similarity_simplematching.SimpleMatchingSimilarity"
        ),
        "swarmauri.similarities.JensenShannonSimilarity": (
            "swarmauri_similarity_jensenshannon.JensenShannonSimilarity"
        ),
        "swarmauri.measurements.DistanceToIdealMeasurement": (
            "swarmauri_measurement_distancetoideal.DistanceToIdealMeasurement"
        ),
        "swarmauri.measurements.NormalizedDeficiencyMeasurement": (
            "swarmauri_measurement_normalizeddeficiency"
            ".NormalizedDeficiencyMeasurement"
        ),
        "swarmauri.measurements.ConfusionMatrixMeasurement": (
            "swarmauri_measurement_confusionmatrix.ConfusionMatrixMeasurement"
        ),
        "swarmauri.measurements.PrecisionMeasurement": (
            "swarmauri_measurement_precision.PrecisionMeasurement"
        ),
        "swarmauri.measurements.RecallMeasurement": (
            "swarmauri_measurement_recall.RecallMeasurement"
        ),
        "swarmauri.measurements.F1Measurement": (
            "swarmauri_measurement_f1.F1Measurement"
        ),
        "swarmauri.measurements.HitRateAtKMeasurement": (
            "swarmauri_measurement_hitrateatk.HitRateAtKMeasurement"
        ),
        "swarmauri.measurements.RelativeReductionMeasurement": (
            "swarmauri_measurement_relativereduction"
            ".RelativeReductionMeasurement"
        ),
        "swarmauri.measurements.SpeedupMeasurement": (
            "swarmauri_measurement_speedup.SpeedupMeasurement"
        ),
        "swarmauri.measurements.CostPerOutcomeMeasurement": (
            "swarmauri_measurement_costperoutcome.CostPerOutcomeMeasurement"
        ),
        "swarmauri.measurements.ThroughputMeasurement": (
            "swarmauri_measurement_throughput.ThroughputMeasurement"
        ),
        "swarmauri.knowledge_archives.CapabilityKnowledgeArchive": (
            "swarmauri_knowledgearchive_capability.CapabilityKnowledgeArchive"
        ),
        "swarmauri.knowledge_archives.ParetoKnowledgeArchive": (
            "swarmauri_knowledgearchive_pareto.ParetoKnowledgeArchive"
        ),
        "swarmauri.knowledge_archives.NegativeKnowledgeArchive": (
            "swarmauri_knowledgearchive_negative.NegativeKnowledgeArchive"
        ),
        "swarmauri.measurements.KnowledgeCompletenessMeasurement": (
            "swarmauri_measurement_knowledgecompleteness"
            ".KnowledgeCompletenessMeasurement"
        ),
        "swarmauri.measurements.KnowledgeGrowthMeasurement": (
            "swarmauri_measurement_knowledgegrowth.KnowledgeGrowthMeasurement"
        ),
        "swarmauri.measurements.KnowledgeGapMeasurement": (
            "swarmauri_measurement_knowledgegap.KnowledgeGapMeasurement"
        ),
        "swarmauri.measurements.ReconciliationGapMeasurement": (
            "swarmauri_measurement_reconciliationgap"
            ".ReconciliationGapMeasurement"
        ),
        "swarmauri.measurements.PreservationMeasurement": (
            "swarmauri_measurement_preservation.PreservationMeasurement"
        ),
        "swarmauri.measurements.RegressionMeasurement": (
            "swarmauri_measurement_regression.RegressionMeasurement"
        ),
        "swarmauri.measurements.ImprovementMeasurement": (
            "swarmauri_measurement_improvement.ImprovementMeasurement"
        ),
        "swarmauri.evaluators.ConvergenceEvaluator": (
            "swarmauri_evaluator_convergence.ConvergenceEvaluator"
        ),
        "swarmauri.evaluators.DiscoveryEvaluator": (
            "swarmauri_evaluator_discovery.DiscoveryEvaluator"
        ),
        "swarmauri.evaluators.PreservationEvaluator": (
            "swarmauri_evaluator_preservation.PreservationEvaluator"
        ),
        "swarmauri.optimizers.ParetoOptimizer": (
            "swarmauri_optimizer_pareto.ParetoOptimizer"
        ),
        "swarmauri.optimizers.WeightedSetCoverOptimizer": (
            "swarmauri_optimizer_weightedsetcover.WeightedSetCoverOptimizer"
        ),
        "swarmauri.optimizers.ReconciliationOptimizer": (
            "swarmauri_optimizer_reconciliation.ReconciliationOptimizer"
        ),
        "swarmauri.optimizers.ExperimentWaveOptimizer": (
            "swarmauri_optimizer_experimentwave.ExperimentWaveOptimizer"
        ),
        "swarmauri.optimizers.UtilityOptimizer": (
            "swarmauri_optimizer_utility.UtilityOptimizer"
        ),
        "swarmauri.search_strategies.ExhaustiveSearchStrategy": (
            "swarmauri_searchstrategy_exhaustive.ExhaustiveSearchStrategy"
        ),
        "swarmauri.search_strategies.BoundedSearchStrategy": (
            "swarmauri_searchstrategy_bounded.BoundedSearchStrategy"
        ),
        "swarmauri.search_strategies.NeighborhoodSearchStrategy": (
            "swarmauri_searchstrategy_neighborhood.NeighborhoodSearchStrategy"
        ),
        "swarmauri.search_strategies.GrammarSearchStrategy": (
            "swarmauri_searchstrategy_grammar.GrammarSearchStrategy"
        ),
        "swarmauri.search_strategies.NegativeKnowledgeSearchStrategy": (
            "swarmauri_searchstrategy_negativeknowledge"
            ".NegativeKnowledgeSearchStrategy"
        ),
        "swarmauri.search_strategies.ModelGuidedSearchStrategy": (
            "swarmauri_searchstrategy_modelguided.ModelGuidedSearchStrategy"
        ),
        "swarmauri.evolution_strategies.MonotonicEvolutionStrategy": (
            "swarmauri_evolutionstrategy_monotonic.MonotonicEvolutionStrategy"
        ),
        "swarmauri.evolution_strategies.DeterministicFirstEvolutionStrategy": (
            "swarmauri_evolutionstrategy_deterministicfirst"
            ".DeterministicFirstEvolutionStrategy"
        ),
        "swarmauri.evolution_strategies.CostAwareEvolutionStrategy": (
            "swarmauri_evolutionstrategy_costaware.CostAwareEvolutionStrategy"
        ),
        "swarmauri.evolution_strategies.ConvergenceFirstEvolutionStrategy": (
            "swarmauri_evolutionstrategy_convergencefirst"
            ".ConvergenceFirstEvolutionStrategy"
        ),
        "swarmauri.measurements.CorrectnessMeasurement": (
            "swarmauri_measurement_correctness.CorrectnessMeasurement"
        ),
        "swarmauri.measurements.ConsistencyMeasurement": (
            "swarmauri_measurement_consistency.ConsistencyMeasurement"
        ),
        "swarmauri.measurements.ConformanceMeasurement": (
            "swarmauri_measurement_conformance.ConformanceMeasurement"
        ),
        "swarmauri.measurements.CoverageMeasurement": (
            "swarmauri_measurement_coverage.CoverageMeasurement"
        ),
        "swarmauri.measurements.FreshnessMeasurement": (
            "swarmauri_measurement_freshness.FreshnessMeasurement"
        ),
        "swarmauri.measurements.RedundancyMeasurement": (
            "swarmauri_measurement_redundancy.RedundancyMeasurement"
        ),
        "swarmauri.measurements.DriftMeasurement": (
            "swarmauri_measurement_drift.DriftMeasurement"
        ),
        "swarmauri.measurements.VerifiabilityMeasurement": (
            "swarmauri_measurement_verifiability.VerifiabilityMeasurement"
        ),
        "swarmauri.evaluators.CorrectnessEvaluator": (
            "swarmauri_evaluator_correctness.CorrectnessEvaluator"
        ),
        "swarmauri.evaluators.ConsistencyEvaluator": (
            "swarmauri_evaluator_consistency.ConsistencyEvaluator"
        ),
        "swarmauri.evaluators.ConformanceEvaluator": (
            "swarmauri_evaluator_conformance.ConformanceEvaluator"
        ),
        "swarmauri.evaluators.CoverageEvaluator": (
            "swarmauri_evaluator_coverage.CoverageEvaluator"
        ),
        "swarmauri.evaluators.FreshnessEvaluator": (
            "swarmauri_evaluator_freshness.FreshnessEvaluator"
        ),
        "swarmauri.evaluators.RedundancyEvaluator": (
            "swarmauri_evaluator_redundancy.RedundancyEvaluator"
        ),
        "swarmauri.evaluators.DriftEvaluator": (
            "swarmauri_evaluator_drift.DriftEvaluator"
        ),
        "swarmauri.evaluators.VerifiabilityEvaluator": (
            "swarmauri_evaluator_verifiability.VerifiabilityEvaluator"
        ),
        "swarmauri.evaluators.MissingnessEvaluator": (
            "swarmauri_evaluator_missingness.MissingnessEvaluator"
        ),
        "swarmauri.evaluators.PackageReadinessEvaluator": (
            "swarmauri_evaluator_package_readiness.PackageReadinessEvaluator"
        ),
        "swarmauri.evaluators.CompositeEvaluator": (
            "swarmauri_evaluator_composite.CompositeEvaluator"
        ),
        "swarmauri.models.SimulatedModel": (
            "swarmauri_model_simulated.SimulatedModel"
        ),
        "swarmauri.models.ReplayModel": "swarmauri_model_replay.ReplayModel",
        "swarmauri.experiments.PairedExperiment": (
            "swarmauri_experiment_paired.PairedExperiment"
        ),
        "swarmauri.experiments.ParallelExperiment": (
            "swarmauri_experiment_parallel.ParallelExperiment"
        ),
        "swarmauri.experiments.ReplayExperiment": (
            "swarmauri_experiment_replay.ReplayExperiment"
        ),
        "swarmauri.experiments.ConvergenceExperiment": (
            "swarmauri_experiment_convergence.ConvergenceExperiment"
        ),
        "swarmauri.benchmarks.EvolutionBenchmark": (
            "swarmauri_benchmark_evolution.EvolutionBenchmark"
        ),
        "swarmauri.measurements.PrevalenceMeasurement": (
            "swarmauri_measurement_prevalence.PrevalenceMeasurement"
        ),
        "swarmauri.measurements.ObservationAgreementMeasurement": (
            "swarmauri_measurement_observationagreement"
            ".ObservationAgreementMeasurement"
        ),
        "swarmauri.measurements.ProfileMeanMeasurement": (
            "swarmauri_measurement_profilemean.ProfileMeanMeasurement"
        ),
        "swarmauri.measurements.DisagreementMeasurement": (
            "swarmauri_measurement_disagreement.DisagreementMeasurement"
        ),
        "swarmauri.measurements.SetOverlapMeasurement": (
            "swarmauri_measurement_setoverlap.SetOverlapMeasurement"
        ),
        "swarmauri.measurements.VariationMeasurement": (
            "swarmauri_measurement_variation.VariationMeasurement"
        ),
        "swarmauri.measurements.MaxDeviationMeasurement": (
            "swarmauri_measurement_maxdeviation.MaxDeviationMeasurement"
        ),
        "swarmauri.measurements.ProbabilityOverlapMeasurement": (
            "swarmauri_measurement_probabilityoverlap"
            ".ProbabilityOverlapMeasurement"
        ),
        "swarmauri.models.VocabularyModel": (
            "swarmauri_model_vocabulary.VocabularyModel"
        ),
        "swarmauri.evaluators.RepositoryEvaluator": (
            "swarmauri_evaluator_repository.RepositoryEvaluator"
        ),
        "swarmauri.evaluators.CandidateEvaluator": (
            "swarmauri_evaluator_candidate.CandidateEvaluator"
        ),
        "swarmauri.experiments.ControlledExperiment": (
            "swarmauri_experiment_controlled.ControlledExperiment"
        ),
        "swarmauri.experiments.HoldoutExperiment": (
            "swarmauri_experiment_holdout.HoldoutExperiment"
        ),
        "swarmauri.guardrails.TokenBudgetPolicy": (
            "swarmauri_policy_tokenbudget.TokenBudgetPolicy"
        ),
        "swarmauri.guardrails.NegativeKnowledgePolicy": (
            "swarmauri_policy_negativeknowledge.NegativeKnowledgePolicy"
        ),
        "swarmauri.measurements.MeanMeasurement": (
            "swarmauri_measurement_mean.MeanMeasurement"
        ),
        "swarmauri.measurements.SumMeasurement": (
            "swarmauri_measurement_sum.SumMeasurement"
        ),
        "swarmauri.measurements.MinimumMeasurement": (
            "swarmauri_measurement_minimum.MinimumMeasurement"
        ),
        "swarmauri.measurements.MaximumMeasurement": (
            "swarmauri_measurement_maximum.MaximumMeasurement"
        ),
        "swarmauri.measurements.MinimumLengthMeasurement": (
            "swarmauri_measurement_minimumlength.MinimumLengthMeasurement"
        ),
        "swarmauri.measurements.MaximumLengthMeasurement": (
            "swarmauri_measurement_maximumlength.MaximumLengthMeasurement"
        ),
        "swarmauri.measurements.MissingnessMeasurement": (
            "swarmauri_measurement_missingness.MissingnessMeasurement"
        ),
        "swarmauri.measurements.PatternMatchingMeasurement": (
            "swarmauri_measurement_patternmatching.PatternMatchingMeasurement"
        ),
        "swarmauri.measurements.RatioOfSumsMeasurement": (
            "swarmauri_measurement_ratioofsums.RatioOfSumsMeasurement"
        ),
        "swarmauri.measurements.StaticMeasurement": (
            "swarmauri_measurement_static.StaticMeasurement"
        ),
        "swarmauri.measurements.UniquenessMeasurement": (
            "swarmauri_measurement_uniqueness.UniquenessMeasurement"
        ),
        "swarmauri.measurements.ZeroMeasurement": (
            "swarmauri_measurement_zero.ZeroMeasurement"
        ),
        "swarmauri.messages.AgentMessage": (
            "swarmauri_standard.messages.AgentMessage"
        ),
        "swarmauri.messages.FunctionMessage": (
            "swarmauri_standard.messages.FunctionMessage"
        ),
        "swarmauri.messages.HumanMessage": (
            "swarmauri_standard.messages.HumanMessage"
        ),
        "swarmauri.messages.SystemMessage": (
            "swarmauri_standard.messages.SystemMessage"
        ),
        # "swarmauri.parsers.BeautifulSoupElementParser":
        # "swarmauri_standard.parsers.BeautifulSoupElementParser",
        "swarmauri.parsers.CSVParser": "swarmauri_parser_csv.CSVParser",
        "swarmauri.parsers.HTMLTagStripParser": (
            "swarmauri_parser_htmltagstrip.HTMLTagStripParser"
        ),
        # "swarmauri.parsers.KeywordExtractorParser":
        # "swarmauri_standard.parsers.KeywordExtractorParser",
        "swarmauri.parsers.Md2HtmlParser": (
            "swarmauri_parser_md2html.Md2HtmlParser"
        ),
        "swarmauri.parsers.OpenAPISpecParser": (
            "swarmauri_parser_openapispec.OpenAPISpecParser"
        ),
        "swarmauri.parsers.PhoneNumberExtractorParser": (
            "swarmauri_parser_phonenumberextractor.PhoneNumberExtractorParser"
        ),
        "swarmauri.parsers.PythonParser": (
            "swarmauri_parser_python.PythonParser"
        ),
        "swarmauri.parsers.RegExParser": (
            "swarmauri_parser_regex.RegExParser"
        ),
        "swarmauri.parsers.URLExtractorParser": (
            "swarmauri_parser_urlextractor.URLExtractorParser"
        ),
        "swarmauri.parsers.XMLParser": "swarmauri_parser_xml.XMLParser",
        "swarmauri.pipelines.Pipeline": (
            "swarmauri_pipeline_default.Pipeline"
        ),
        "swarmauri.prompts.Prompt": "swarmauri_prompt_default.Prompt",
        "swarmauri.prompts.PromptGenerator": (
            "swarmauri_prompt_promptgenerator.PromptGenerator"
        ),
        "swarmauri.prompts.PromptMatrix": (
            "swarmauri_prompt_promptmatrix.PromptMatrix"
        ),
        "swarmauri.prompt_templates.PromptTemplate": (
            "swarmauri_prompttemplate_default.PromptTemplate"
        ),
        "swarmauri.schema_converters.AnthropicSchemaConverter": (
            "swarmauri_schemaconverter_anthropic.AnthropicSchemaConverter"
        ),
        "swarmauri.schema_converters.CohereSchemaConverter": (
            "swarmauri_schemaconverter_cohere.CohereSchemaConverter"
        ),
        "swarmauri.schema_converters.GeminiSchemaConverter": (
            "swarmauri_schemaconverter_gemini.GeminiSchemaConverter"
        ),
        "swarmauri.schema_converters.GroqSchemaConverter": (
            "swarmauri_schemaconverter_groq.GroqSchemaConverter"
        ),
        "swarmauri.schema_converters.MistralSchemaConverter": (
            "swarmauri_schemaconverter_mistral.MistralSchemaConverter"
        ),
        "swarmauri.schema_converters.OpenAISchemaConverter": (
            "swarmauri_schemaconverter_openai.OpenAISchemaConverter"
        ),
        "swarmauri.schema_converters.ShuttleAISchemaConverter": (
            "swarmauri_schemaconverter_shuttleai.ShuttleAISchemaConverter"
        ),
        "swarmauri.service_registries.ServiceRegistry": (
            "swarmauri_serviceregistry_default.ServiceRegistry"
        ),
        "swarmauri.state.DictState": "swarmauri_state_dict.DictState",
        "swarmauri.swarms.Swarm": "swarmauri_swarm_default.Swarm",
        "swarmauri.task_mgmt_strategies.RoundRobinStrategy": (
            "swarmauri_taskstrategy_roundrobin.RoundRobinStrategy"
        ),
        "swarmauri.toolkits.AccessibilityToolkit": (
            "swarmauri_toolkit_accessibility.AccessibilityToolkit"
        ),
        "swarmauri.toolkits.Toolkit": "swarmauri_standard.toolkits.Toolkit",
        "swarmauri.tools.AdditionTool": (
            "swarmauri_standard.tools.AdditionTool"
        ),
        "swarmauri.tools.AutomatedReadabilityIndexTool": (
            "swarmauri_tool_automatedreadabilityindex.AutomatedReadabilityIndexTool"
        ),
        "swarmauri.tools.CalculatorTool": (
            "swarmauri_standard.tools.CalculatorTool"
        ),
        "swarmauri.tools.CodeExtractorTool": (
            "swarmauri_standard.tools.CodeExtractorTool"
        ),
        "swarmauri.tools.CodeInterpreterTool": (
            "swarmauri_standard.tools.CodeInterpreterTool"
        ),
        "swarmauri.tools.ColemanLiauIndexTool": (
            "swarmauri_tool_colemanliauindex.ColemanLiauIndexTool"
        ),
        "swarmauri.tools.FleschKincaidTool": (
            "swarmauri_tool_fleschkincaid.FleschKincaidTool"
        ),
        "swarmauri.tools.FleschReadingEaseTool": (
            "swarmauri_tool_fleschreadingease.FleschReadingEaseTool"
        ),
        "swarmauri.tools.GunningFogTool": (
            "swarmauri_tool_gunningfog.GunningFogTool"
        ),
        "swarmauri.tools.ImportMemoryModuleTool": (
            "swarmauri_standard.tools.ImportMemoryModuleTool"
        ),
        "swarmauri.tools.JSONRequestsTool": (
            "swarmauri_standard.tools.JSONRequestsTool"
        ),
        # "swarmauri.tools.MatplotlibCsvTool":
        # "swarmauri_standard.tools.MatplotlibCsvTool",
        # "swarmauri.tools.MatplotlibTool":
        # "swarmauri_standard.tools.MatplotlibTool",
        "swarmauri.tools.SubprocessTool": (
            "swarmauri_tool_subprocess.SubprocessTool"
        ),
        "swarmauri.tools.Parameter": "swarmauri_standard.tools.Parameter",
        "swarmauri.tools.RequestsTool": (
            "swarmauri_standard.tools.RequestsTool"
        ),
        "swarmauri.tools.SentenceComplexityTool": (
            "swarmauri_standard.tools.SentenceComplexityTool"
        ),
        "swarmauri.tools.TemperatureConverterTool": (
            "swarmauri_standard.tools.TemperatureConverterTool"
        ),
        "swarmauri.tools.TestTool": "swarmauri_standard.tools.TestTool",
        "swarmauri.tools.WeatherTool": "swarmauri_standard.tools.WeatherTool",
        "swarmauri.tracing.CallableTracer": (
            "swarmauri_tracing.CallableTracer"
        ),
        "swarmauri.tracing.ChainTracer": ("swarmauri_tracing.ChainTracer"),
        "swarmauri.tracing.SimpleTraceContext": (
            "swarmauri_tracing.SimpleTraceContext"
        ),
        "swarmauri.tracing.SimpleTracer": ("swarmauri_tracing.SimpleTracer"),
        "swarmauri.tracing.TracedVariable": (
            "swarmauri_tracing.TracedVariable"
        ),
        "swarmauri.tracing.VariableTracer": (
            "swarmauri_tracing.VariableTracer"
        ),
        "swarmauri.transports.HttpsUnicastTransport": (
            "swarmauri_transport_https_unicast.HttpsUnicastTransport"
        ),
        "swarmauri.transports.RetryingHttpClient": (
            "swarmauri_transport_retry.RetryingHttpClient"
        ),
        "swarmauri.transports.PubSubTransport": (
            "swarmauri_transport_pubsub.PubSubTransport"
        ),
        ###
        # Utils
        ##
        "swarmauri.utils.LazyLoader": "swarmauri_standard.utils.LazyLoader",
        "swarmauri.utils._get_subclasses": (
            "swarmauri_standard.utils._get_subclasses"
        ),
        "swarmauri.utils._lazy_import": (
            "swarmauri_standard.utils._lazy_import"
        ),
        "swarmauri.utils.apply_metaclass": (
            "swarmauri_standard.utils.apply_metaclass"
        ),
        "swarmauri.utils.base64_encoder": (
            "swarmauri_standard.utils.base64_encoder"
        ),
        "swarmauri.utils.base64_to_file_path": (
            "swarmauri_standard.utils.base64_to_file_path"
        ),
        "swarmauri.utils.base64_to_in_memory_img": (
            "swarmauri_standard.utils.base64_to_in_memory_img"
        ),
        "swarmauri.utils.decorate": "swarmauri_standard.utils.decorate",
        "swarmauri.utils.duration_manager": (
            "swarmauri_standard.utils.duration_manager"
        ),
        "swarmauri.utils.file_path_to_base64": (
            "swarmauri_standard.utils.file_path_to_base64"
        ),
        "swarmauri.utils.file_path_to_in_memory_img": (
            "swarmauri_standard.utils.file_path_to_in_memory_img"
        ),
        "swarmauri.utils.get_class_hash": (
            "swarmauri_standard.utils.get_class_hash"
        ),
        "swarmauri.utils.img_url_to_base64": (
            "swarmauri_standard.utils.img_url_to_base64"
        ),
        "swarmauri.utils.img_url_to_file_path": (
            "swarmauri_standard.utils.img_url_to_file_path"
        ),
        "swarmauri.utils.img_url_to_in_memory_img": (
            "swarmauri_standard.utils.img_url_to_in_memory_img"
        ),
        "swarmauri.utils.in_memory_img_to_base64": (
            "swarmauri_standard.utils.in_memory_img_to_base64"
        ),
        "swarmauri.utils.in_memory_img_to_file_path": (
            "swarmauri_standard.utils.in_memory_img_to_file_path"
        ),
        "swarmauri.utils.json_validator": (
            "swarmauri_standard.utils.json_validator"
        ),
        "swarmauri.utils.load_documents_from_folder": (
            "swarmauri_standard.utils.load_documents_from_folder"
        ),
        "swarmauri.utils.load_documents_from_json": (
            "swarmauri_standard.utils.load_documents_from_json"
        ),
        "swarmauri.utils.memoize": "swarmauri_standard.utils.memoize",
        "swarmauri.utils.method_signature_extractor_decorator": (
            "swarmauri_standard.utils.method_signature_extractor_decorator"
        ),
        "swarmauri.utils.print_notebook_metadata": (
            "swarmauri_standard.utils.print_notebook_metadata"
        ),
        "swarmauri.utils.retry_decorator": (
            "swarmauri_retry_http.retry_decorator"
        ),
        "swarmauri.utils.sql_log": "swarmauri_standard.utils.sql_log",
        "swarmauri.utils.timeout_wrapper": (
            "swarmauri_standard.utils.timeout_wrapper"
        ),
        ###
        # Vector Stores
        ###
        "swarmauri.vector_stores.SqliteVectorStore": (
            "swarmauri_standard.vector_stores.SqliteVectorStore"
        ),
        "swarmauri.vector_stores.TfidfVectorStore": (
            "swarmauri_vectorstore_local_tfidf.TfidfVectorStore"
        ),
        "swarmauri.vectors.Vector": "swarmauri_vector_default.Vector",
        # extra
        "swarmauri.vector_stores.Doc2vecVectorStore": (
            "swarmauri_vectorstore_doc2vec.Doc2vecVectorStore"
        ),
        "swarmauri.embeddings.Doc2VecEmbedding": (
            "swarmauri_embedding_doc2vec.Doc2VecEmbedding"
        ),
        "swarmauri.tools.SkillExecutionTool": (
            "swarmauri_tool_skill_execution.SkillExecutionTool"
        ),
        "swarmauri.parsers.KeywordExtractorParser": (
            "swarmauri_parser_keywordextractor.KeywordExtractorParser"
        ),
        "swarmauri.embeddings.NmfEmbedding": (
            "swarmauri_embedding_nmf.NmfEmbedding"
        ),
        "swarmauri.parsers.BeautifulSoupElementParser": (
            "swarmauri_parser_beautifulsoupelement.BeautifulSoupElementParser"
        ),
        "swarmauri.loggers.Logger": "swarmauri_logger_default.Logger",
        "swarmauri.logger_handlers.StreamHandler": (
            "swarmauri_loggerhandler_stream.StreamLoggingHandler"
        ),
        "swarmauri.logger_formatters.LoggerFormatter": (
            "swarmauri_loggerformatter_logger.LoggerFormatter"
        ),
        "swarmauri.middlewares.BulkheadMiddleware": (
            "swarmauri_middleware_bulkhead.BulkheadMiddleware"
        ),
        "swarmauri.middlewares.CacheControlMiddleware": (
            "swarmauri_middleware_cachecontrol.CacheControlMiddleware"
        ),
        "swarmauri.middlewares.CustomCORSMiddleware": (
            "swarmauri_middleware_cors.CustomCORSMiddleware"
        ),
        "swarmauri.middlewares.ExceptionHandlingMiddleware": (
            "swarmauri_middleware_exceptionhadling.ExceptionHandlingMiddleware"
        ),
        "swarmauri.middlewares.GzipCompressionMiddleware": (
            "swarmauri_middleware_gzipcompression.GzipCompressionMiddleware"
        ),
        "swarmauri.middlewares.JWTMiddleware": (
            "swarmauri_middleware_jwt.JWTMiddleware"
        ),
        "swarmauri.middlewares.LlamaGuardMiddleware": (
            "swarmauri_middleware_llamaguard.LlamaGuardMiddleware"
        ),
        "swarmauri.middlewares.LoggingMiddleware": (
            "swarmauri_middleware_logging.LoggingMiddleware"
        ),
        "swarmauri.middlewares.RateLimitMiddleware": (
            "swarmauri_middleware_ratelimit.RateLimitMiddleware"
        ),
        "swarmauri.middlewares.SecurityHeadersMiddleware": (
            "swarmauri_middleware_sercurityheaders.SecurityHeadersMiddleware"
        ),
        "swarmauri.middlewares.SessionMiddleware": (
            "swarmauri_middleware_session.SessionMiddleware"
        ),
        "swarmauri.middlewares.TimerMiddleware": (
            "swarmauri_middleware_time.TimerMiddleware"
        ),
        "swarmauri.rate_limits.TokenBucketRateLimit": (
            "swarmauri_ratelimit_tokenbucket.TokenBucketRateLimit"
        ),
        "swarmauri.crypto.ParamikoCrypto": (
            "swarmauri_crypto_paramiko.ParamikoCrypto"
        ),
        "swarmauri.crypto.PGPCrypto": "swarmauri_crypto_pgp.PGPCrypto",
        "swarmauri.mre_cryptos.ShamirMreCrypto": (
            "swarmauri_mre_crypto_shamir.ShamirMreCrypto"
        ),
        "swarmauri.mre_crypto.KeyringMreCrypto": (
            "swarmauri_mre_crypto_keyring.KeyringMreCrypto"
        ),
        "swarmauri.mre_crypto.AgeMreCrypto": (
            "swarmauri_mre_crypto_age.AgeMreCrypto"
        ),
        "swarmauri.mre_crypto.PGPSealMreCrypto": (
            "swarmauri_mre_crypto_pgp.PGPSealMreCrypto"
        ),
        "swarmauri.secret.AutoGpgSecretDrive": (
            "swarmauri_secret_autogpg.AutoGpgSecretDrive"
        ),
    }
    _KNOWN_GROUPS_CACHE: set[str] | None = None
    SECOND_CLASS_REGISTRY: dict[str, str] = {
        "swarmauri.agents.WimseResearchAgent": (
            "swarmauri_agent_wimse.WimseResearchAgent"
        ),
        "swarmauri.tools.WimseFileTool": "swarmauri_agent_wimse.WimseFileTool",
        "swarmauri.agents.MissingnessAgent": (
            "swarmauri_agent_missingness.MissingnessAgent"
        ),
        "swarmauri.tools.MatplotlibCsvTool": (
            "swarmauri_tool_matplotlib.MatplotlibCsvTool"
        ),
        "swarmauri.tools.MatplotlibTool": (
            "swarmauri_tool_matplotlib.MatplotlibTool"
        ),
        "swarmauri.storage_adapters.MinioStorageAdapter": (
            "swarmauri_storage_minio.MinioStorageAdapter"
        ),
        "swarmauri.storage_adapters.S3StorageAdapter": (
            "swarmauri_storage_s3.S3StorageAdapter"
        ),
        "swarmauri.storage_adapters.S3FSStorageAdapter": (
            "swarmauri_storage_s3fs.S3FSStorageAdapter"
        ),
        "swarmauri.storage_adapters.GithubReleaseStorageAdapter": (
            "swarmauri_storage_github_release.GithubReleaseStorageAdapter"
        ),
        "swarmauri.image_storage.ImgBBStorage": (
            "swarmauri_storage_imgbb.ImgBBStorage"
        ),
        "swarmauri.toolkits.ImageToolkit": (
            "swarmauri_toolkit_image.ImageToolkit"
        ),
        "swarmauri.agents.ImageToolAgent": (
            "swarmauri_agent_image_tool.ImageToolAgent"
        ),
        "swarmauri.agents.ImageSkillAgent": (
            "swarmauri_agent_image_skill.ImageSkillAgent"
        ),
        "swarmauri.tools.GenerateImageTool": (
            "swarmauri_tool_generateimage.GenerateImageTool"
        ),
        "swarmauri.toolkits.ReviewToolkit": (
            "swarmauri_toolkit_review.ReviewToolkit"
        ),
        "swarmauri.tools.SignImageTool": (
            "swarmauri_tool_signimage.SignImageTool"
        ),
        "swarmauri.tools.VerifyImageTool": (
            "swarmauri_tool_verifyimage.VerifyImageTool"
        ),
        "swarmauri.benchmarks.RepositoryDevelopmentBenchmark": (
            "swarmauri_benchmark_repositorydevelopment"
            ".RepositoryDevelopmentBenchmark"
        ),
        "swarmauri.benchmarks.PythonBindingsBenchmark": (
            "swarmauri_benchmark_pythonbindings.PythonBindingsBenchmark"
        ),
        "swarmauri.models.BoundedLlamaModel": (
            "swarmauri_model_boundedllama.BoundedLlamaModel"
        ),
        "swarmauri.models.QwenCoderModel": (
            "swarmauri_model_qwencoder.QwenCoderModel"
        ),
        "swarmauri.models.TransformersModel": (
            "swarmauri_model_transformers.TransformersModel"
        ),
        "swarmauri.crypto.RustCrypto": "swarmauri_crypto_rust.RustCrypto",
        "swarmauri.cryptos.OpenSslCrypto": (
            "swarmauri_crypto_openssl.OpenSslCrypto"
        ),
        "swarmauri.mre_cryptos.HybridMreCrypto": (
            "swarmauri_mre_crypto_hybrid.HybridMreCrypto"
        ),
        "swarmauri.mre_cryptos.MlKemMreCrypto": (
            "swarmauri_mre_crypto_mlkem.MlKemMreCrypto"
        ),
        "swarmauri.cryptos.AesCrypto": "swarmauri_crypto_aes.AesCrypto",
        "swarmauri.cryptos.ChaChaCrypto": (
            "swarmauri_crypto_chacha.ChaChaCrypto"
        ),
        "swarmauri.key_providers.TpmKeyProvider": (
            "swarmauri_keyprovider_tpm.TpmKeyProvider"
        ),
        "swarmauri.pop_signers.WimseSigner": "swarmauri_pop_wimse.WimseSigner",
        "swarmauri.pop_verifiers.WimseVerifier": (
            "swarmauri_pop_wimse.WimseVerifier"
        ),
        "swarmauri.signings.MlDsaSigner": (
            "swarmauri_signing_mldsa.MlDsaSigner"
        ),
        "swarmauri.cert_services.AwsKmsCertService": (
            "swarmauri_certservice_aws_kms.AwsKmsCertService.AwsKmsCertService"
        ),
        "swarmauri.cert_services.AzureKeyVaultCertService": (
            "swarmauri_certs_azure."
            "certs.AzureKeyVaultCertService.AzureKeyVaultCertService"
        ),
        "swarmauri.cert_services.CfsslCertService": (
            "swarmauri_certs_cfssl.CfsslCertService.CfsslCertService"
        ),
        "swarmauri.cert_services.CrlVerifyService": (
            "swarmauri_certs_crlverifyservice."
            "CrlVerifyService.CrlVerifyService"
        ),
        "swarmauri.cert_services.GcpKmsCertService": (
            "swarmauri_certservice_gcpkms.GcpKmsCertService.GcpKmsCertService"
        ),
        "swarmauri.cert_services.LocalCaCertService": (
            "swarmauri_certs_local_ca.LocalCaCertService"
        ),
        "swarmauri.cert_services.MsAdcsCertService": (
            "swarmauri_certservice_ms_adcs.MsAdcsCertService.MsAdcsCertService"
        ),
        "swarmauri.cert_services.Pkcs11CertService": (
            "swarmauri_certs_pkcs11.Pkcs11CertService"
        ),
        "swarmauri.cert_services.ScepCertService": (
            "swarmauri_certservice_scep.ScepCertService.ScepCertService"
        ),
        "swarmauri.cert_services.SelfSignedCertificate": (
            "swarmauri_certs_self_signed.SelfSignedCertificate"
        ),
        "swarmauri.cert_services.StepCaCertService": (
            "swarmauri_certservice_stepca.StepCaCertService.StepCaCertService"
        ),
        "swarmauri.certs.AcmeCertService": (
            "swarmauri_certs_acme.AcmeCertService.AcmeCertService"
        ),
        "swarmauri.certs.CompositeCertService": (
            "swarmauri_certs_composite.CompositeCertService"
        ),
        "swarmauri.certs.CsrOnlyService": (
            "swarmauri_certs_csronly.CsrOnlyService"
        ),
        "swarmauri.certs.OcspVerifyService": (
            "swarmauri_certs_ocspverify.OcspVerifyService.OcspVerifyService"
        ),
        "swarmauri.certs.RemoteCaCertService": (
            "swarmauri_certs_remote_ca.RemoteCaCertService"
        ),
        "swarmauri.certs.X509CertService": (
            "swarmauri_certs_x509.X509CertService"
        ),
        "swarmauri.certs.X509VerifyService": (
            "swarmauri_certs_x509verify.X509VerifyService"
        ),
        "swarmauri.cert_services.OpenBaoCertService": (
            "swarmauri_certservice_openbao.OpenBaoCertService"
        ),
        "swarmauri.cert_services.TrufoCertService": (
            "swarmauri_certservice_trufo.TrufoCertService"
        ),
        "swarmauri.cert_services.SslComCertService": (
            "swarmauri_certservice_sslcom.SslComCertService"
        ),
        "swarmauri.cert_services.DigiCertCertService": (
            "swarmauri_certservice_digicert.DigiCertCertService"
        ),
        "swarmauri.cert_services.TrustAsiaCertService": (
            "swarmauri_certservice_trustasia.TrustAsiaCertService"
        ),
        "swarmauri.cert_services.EstCertService": (
            "swarmauri_certservice_est.EstCertService"
        ),
        "swarmauri.cert_services.C2paCertService": (
            "swarmauri_certs_c2pa.C2paCertService"
        ),
        "swarmauri.signings.OpenBaoSigner": (
            "swarmauri_signing_openbao.OpenBaoSigner"
        ),
        "swarmauri.signings.SlhDsaSigner": (
            "swarmauri_signing_slhdsa.SlhDsaSigner"
        ),
        "swarmauri.cryptos.RustCrypto": "swarmauri_crypto_rust.RustCrypto",
        "swarmauri.clients.MCPClient": "swarmauri_client_mcp.MCPClient",
        "swarmauri.clients.WebMCPClient": (
            "swarmauri_client_webmcp.WebMCPClient"
        ),
        "swarmauri.browsers.PlaywrightBrowser": (
            "swarmauri_browser_playwright.PlaywrightBrowser"
        ),
        "swarmauri.toolkits.ClientToolkit": (
            "swarmauri_toolkit_client.ClientToolkit"
        ),
        "swarmauri.tools.ClientTool": "swarmauri_toolkit_client.ClientTool",
        "swarmauri.toolkits.BrowserToolkit": (
            "swarmauri_toolkit_browser.BrowserToolkit"
        ),
        "swarmauri.tools.BrowserNavigateTool": (
            "swarmauri_toolkit_browser.BrowserNavigateTool"
        ),
        "swarmauri.tools.BrowserBackTool": (
            "swarmauri_toolkit_browser.BrowserBackTool"
        ),
        "swarmauri.tools.BrowserForwardTool": (
            "swarmauri_toolkit_browser.BrowserForwardTool"
        ),
        "swarmauri.tools.BrowserReloadTool": (
            "swarmauri_toolkit_browser.BrowserReloadTool"
        ),
        "swarmauri.tools.BrowserSnapshotTool": (
            "swarmauri_toolkit_browser.BrowserSnapshotTool"
        ),
        "swarmauri.tools.BrowserScreenshotTool": (
            "swarmauri_toolkit_browser.BrowserScreenshotTool"
        ),
        "swarmauri.tools.BrowserGetTextTool": (
            "swarmauri_toolkit_browser.BrowserGetTextTool"
        ),
        "swarmauri.tools.BrowserGetTitleTool": (
            "swarmauri_toolkit_browser.BrowserGetTitleTool"
        ),
        "swarmauri.tools.BrowserClickTool": (
            "swarmauri_toolkit_browser.BrowserClickTool"
        ),
        "swarmauri.tools.BrowserFillTool": (
            "swarmauri_toolkit_browser.BrowserFillTool"
        ),
        "swarmauri.tools.BrowserSelectTool": (
            "swarmauri_toolkit_browser.BrowserSelectTool"
        ),
        "swarmauri.tools.BrowserCheckTool": (
            "swarmauri_toolkit_browser.BrowserCheckTool"
        ),
        "swarmauri.tools.BrowserHoverTool": (
            "swarmauri_toolkit_browser.BrowserHoverTool"
        ),
        "swarmauri.tools.BrowserPressTool": (
            "swarmauri_toolkit_browser.BrowserPressTool"
        ),
        "swarmauri.tools.BrowserTypeTool": (
            "swarmauri_toolkit_browser.BrowserTypeTool"
        ),
        "swarmauri.tools.BrowserScrollTool": (
            "swarmauri_toolkit_browser.BrowserScrollTool"
        ),
        "swarmauri.tools.BrowserDragTool": (
            "swarmauri_toolkit_browser.BrowserDragTool"
        ),
        "swarmauri.tools.BrowserWaitForTool": (
            "swarmauri_toolkit_browser.BrowserWaitForTool"
        ),
        "swarmauri.tools.BrowserListTabsTool": (
            "swarmauri_toolkit_browser.BrowserListTabsTool"
        ),
        "swarmauri.tools.BrowserOpenTabTool": (
            "swarmauri_toolkit_browser.BrowserOpenTabTool"
        ),
        "swarmauri.tools.BrowserSwitchTabTool": (
            "swarmauri_toolkit_browser.BrowserSwitchTabTool"
        ),
        "swarmauri.tools.BrowserCloseTabTool": (
            "swarmauri_toolkit_browser.BrowserCloseTabTool"
        ),
        "swarmauri.tools.BrowserUploadTool": (
            "swarmauri_toolkit_browser.BrowserUploadTool"
        ),
        "swarmauri.tools.BrowserDownloadTool": (
            "swarmauri_toolkit_browser.BrowserDownloadTool"
        ),
        "swarmauri.tools.BrowserHandleDialogTool": (
            "swarmauri_toolkit_browser.BrowserHandleDialogTool"
        ),
        "swarmauri.clients.CDPClient": "swarmauri_client_cdp.CDPClient",
        "swarmauri.clients.WebDriverClient": (
            "swarmauri_client_webdriver.WebDriverClient"
        ),
        "swarmauri.clients.WebDriverBiDiClient": (
            "swarmauri_client_webdriver_bidi.WebDriverBiDiClient"
        ),
        "swarmauri.clients.OpenAPIClient": (
            "swarmauri_client_openapi.OpenAPIClient"
        ),
        "swarmauri.browsers.SeleniumBrowser": (
            "swarmauri_browser_selenium.SeleniumBrowser"
        ),
        "swarmauri.browsers.CDPBrowser": "swarmauri_browser_cdp.CDPBrowser",
        "swarmauri.browsers.WebDriverBrowser": (
            "swarmauri_browser_webdriver.WebDriverBrowser"
        ),
        "swarmauri.browsers.WebDriverBiDiBrowser": (
            "swarmauri_browser_webdriver_bidi.WebDriverBiDiBrowser"
        ),
        "swarmauri.clients.GraphQLClient": (
            "swarmauri_client_graphql.GraphQLClient"
        ),
        "swarmauri.clients.GRPCClient": "swarmauri_client_grpc.GRPCClient",
        "swarmauri.clients.A2AClient": "swarmauri_client_a2a.A2AClient",
        "swarmauri.browsers.ExtensionBrowser": (
            "swarmauri_browser_extension.ExtensionBrowser"
        ),
        "swarmauri.browsers.RemoteBrowser": (
            "swarmauri_browser_remote.RemoteBrowser"
        ),
        "swarmauri.toolkits.MCPToolkit": (
            "swarmauri_toolkit_mcpclient.MCPToolkit"
        ),
        "swarmauri.video_lipsync.SyncLabsLipSync": (
            "swarmauri_video_lipsync_synclabs.SyncLabsLipSync"
        ),
        "swarmauri.model_providers.GeminiProvider": (
            "swarmauri_provider_gemini.GeminiProvider"
        ),
        "swarmauri.model_providers.OpenAIProvider": (
            "swarmauri_provider_openai.OpenAIProvider"
        ),
        "swarmauri.model_providers.OpenRouterProvider": (
            "swarmauri_provider_openrouter.OpenRouterProvider"
        ),
        "swarmauri.model_providers.XAIProvider": (
            "swarmauri_provider_xai.XAIProvider"
        ),
        "swarmauri.model_providers.QwenProvider": (
            "swarmauri_provider_qwen.QwenProvider"
        ),
        "swarmauri.model_providers.AmazonNovaProvider": (
            "swarmauri_provider_amazon_nova.AmazonNovaProvider"
        ),
        "swarmauri.live_models.GeminiLiveModel": (
            "swarmauri_live_model_gemini.GeminiLiveModel"
        ),
        "swarmauri.live_models.OpenAIRealtimeModel": (
            "swarmauri_live_model_openai.OpenAIRealtimeModel"
        ),
        "swarmauri.live_models.OpenAIResponsesWSModel": (
            "swarmauri_live_model_openai.OpenAIResponsesWSModel"
        ),
        "swarmauri.live_models.XAIRealtimeModel": (
            "swarmauri_live_model_xai.XAIRealtimeModel"
        ),
        "swarmauri.live_models.QwenOmniRealtimeModel": (
            "swarmauri_live_model_qwen.QwenOmniRealtimeModel"
        ),
        "swarmauri.live_models.NovaSonicLiveModel": (
            "swarmauri_live_model_amazon_nova.NovaSonicLiveModel"
        ),
        "swarmauri.agents.RealtimeAgent": (
            "swarmauri_agent_realtime.RealtimeAgent"
        ),
        "swarmauri.transports.HttpxClient": (
            "swarmauri_transport_httpx.HttpxClient"
        ),
        "swarmauri.transports.WebSocketClient": (
            "swarmauri_transport_websocket.WebSocketClient"
        ),
        "swarmauri.transports.AwsEventStreamClient": (
            "swarmauri_transport_aws_eventstream.AwsEventStreamClient"
        ),
        "swarmauri.tools.QueryImageVectorStoreTool": (
            "swarmauri_tool_queryimagevectorstore.QueryImageVectorStoreTool"
        ),
        "swarmauri.tools.QueryKnowledgeBaseTool": (
            "swarmauri_tool_queryknowledgebase.QueryKnowledgeBaseTool"
        ),
        "swarmauri.image_gens.LeptonAIImgGenModel": (
            "swarmauri_llm_leptonai.LeptonAIImgGenModel"
        ),
        "swarmauri.llms.AI21StudioModel": "swarmauri_llm_ai21.AI21StudioModel",
        "swarmauri.image_gens.OpenRouterImgGenModel": (
            "swarmauri_llm_openrouter.OpenRouterImgGenModel"
        ),
        "swarmauri.llms.AnthropicModel": (
            "swarmauri_llm_anthropic.AnthropicModel"
        ),
        "swarmauri.llms.AnthropicToolModel": (
            "swarmauri_llm_anthropic.AnthropicToolModel"
        ),
        "swarmauri.llms.AzureOpenAIModel": (
            "swarmauri_llm_azureopenai.AzureOpenAIModel"
        ),
        "swarmauri.llms.AzureOpenAIToolModel": (
            "swarmauri_llm_azureopenai.AzureOpenAIToolModel"
        ),
        "swarmauri.llms.CerebrasModel": "swarmauri_llm_cerebras.CerebrasModel",
        "swarmauri.llms.CloudflareWorkersAIModel": (
            "swarmauri_llm_cloudflare.CloudflareWorkersAIModel"
        ),
        "swarmauri.llms.CloudflareWorkersAIToolModel": (
            "swarmauri_llm_cloudflare.CloudflareWorkersAIToolModel"
        ),
        "swarmauri.llms.CohereModel": "swarmauri_llm_cohere.CohereModel",
        "swarmauri.llms.CohereToolModel": (
            "swarmauri_llm_cohere.CohereToolModel"
        ),
        "swarmauri.llms.DeepInfraModel": (
            "swarmauri_llm_deepinfra.DeepInfraModel"
        ),
        "swarmauri.llms.DeepSeekModel": "swarmauri_llm_deepseek.DeepSeekModel",
        "swarmauri.llms.FalAIVisionModel": (
            "swarmauri_llm_falai.FalAIVisionModel"
        ),
        "swarmauri.llms.GeminiProModel": "swarmauri_llm_gemini.GeminiProModel",
        "swarmauri.llms.GeminiToolModel": (
            "swarmauri_llm_gemini.GeminiToolModel"
        ),
        "swarmauri.llms.GroqAIAudio": "swarmauri_llm_groq.GroqAIAudio",
        "swarmauri.llms.GroqModel": "swarmauri_llm_groq.GroqModel",
        "swarmauri.llms.GroqToolModel": "swarmauri_llm_groq.GroqToolModel",
        "swarmauri.llms.GroqVisionModel": "swarmauri_llm_groq.GroqVisionModel",
        "swarmauri.llms.HyperbolicAudioTTS": (
            "swarmauri_llm_hyperbolic.HyperbolicAudioTTS"
        ),
        "swarmauri.llms.HyperbolicModel": (
            "swarmauri_llm_hyperbolic.HyperbolicModel"
        ),
        "swarmauri.llms.HyperbolicVisionModel": (
            "swarmauri_llm_hyperbolic.HyperbolicVisionModel"
        ),
        "swarmauri.llms.LeptonAIModel": "swarmauri_llm_leptonai.LeptonAIModel",
        "swarmauri.inference_servers.LlamaCppInferenceServer": (
            "swarmauri_llm_llamacpp.LlamaCppInferenceServer"
        ),
        "swarmauri.llms.LlamaCppModel": "swarmauri_llm_llamacpp.LlamaCppModel",
        "swarmauri.llms.MistralModel": "swarmauri_llm_mistral.MistralModel",
        "swarmauri.llms.MistralToolModel": (
            "swarmauri_llm_mistral.MistralToolModel"
        ),
        "swarmauri.llms.NvidiaNIMModel": (
            "swarmauri_llm_nvidia_nim.NvidiaNIMModel"
        ),
        "swarmauri.llms.NvidiaNIMToolModel": (
            "swarmauri_llm_nvidia_nim.NvidiaNIMToolModel"
        ),
        "swarmauri.llms.OpenAIAudio": "swarmauri_llm_openai.OpenAIAudio",
        "swarmauri.llms.OpenAIAudioTTS": "swarmauri_llm_openai.OpenAIAudioTTS",
        "swarmauri.llms.OpenAIReasonModel": (
            "swarmauri_llm_openai.OpenAIReasonModel"
        ),
        "swarmauri.llms.OpenAIModel": "swarmauri_llm_openai.OpenAIModel",
        "swarmauri.llms.OpenRouterModel": (
            "swarmauri_llm_openrouter.OpenRouterModel"
        ),
        "swarmauri.llms.OpenAIToolModel": (
            "swarmauri_llm_openai.OpenAIToolModel"
        ),
        "swarmauri.llms.PerplexityModel": (
            "swarmauri_llm_perplexity.PerplexityModel"
        ),
        "swarmauri.llms.WhisperLargeModel": (
            "swarmauri_llm_whisper.WhisperLargeModel"
        ),
        "swarmauri.llms.XAIModel": "swarmauri_llm_xai.XAIModel",
        "swarmauri.llms.XAIToolModel": "swarmauri_llm_xai.XAIToolModel",
        "swarmauri.tool_llms.DeepInfraToolModel": (
            "swarmauri_llm_deepinfra.DeepInfraToolModel"
        ),
        "swarmauri.tool_llms.OpenAIToolModel": (
            "swarmauri_llm_openai.OpenAIToolModel"
        ),
        "swarmauri.tool_llms.OpenRouterToolModel": (
            "swarmauri_llm_openrouter.OpenRouterToolModel"
        ),
        "swarmauri.tool_llms.AnthropicToolModel": (
            "swarmauri_llm_anthropic.AnthropicToolModel"
        ),
        "swarmauri.tool_llms.AzureOpenAIToolModel": (
            "swarmauri_llm_azureopenai.AzureOpenAIToolModel"
        ),
        "swarmauri.tool_llms.CohereToolModel": (
            "swarmauri_llm_cohere.CohereToolModel"
        ),
        "swarmauri.tool_llms.GeminiToolModel": (
            "swarmauri_llm_gemini.GeminiToolModel"
        ),
        "swarmauri.tool_llms.GroqToolModel": (
            "swarmauri_llm_groq.GroqToolModel"
        ),
        "swarmauri.tool_llms.MistralToolModel": (
            "swarmauri_llm_mistral.MistralToolModel"
        ),
        "swarmauri.tool_llms.CloudflareWorkersAIToolModel": (
            "swarmauri_llm_cloudflare.CloudflareWorkersAIToolModel"
        ),
        "swarmauri.tool_llms.NvidiaNIMToolModel": (
            "swarmauri_llm_nvidia_nim.NvidiaNIMToolModel"
        ),
        "swarmauri.tool_llms.XAIToolModel": "swarmauri_llm_xai.XAIToolModel",
        "swarmauri.vlms.OpenRouterVLM": (
            "swarmauri_llm_openrouter.OpenRouterVLM"
        ),
    }
    THIRD_CLASS_REGISTRY: dict[str, str] = {
        "swarmauri.plugins.ReviewBenchPlugin": (
            "swarmauri_plugin_review_bench.ReviewBenchPlugin"
        ),
        "swarmauri.plugins.RepoReviewPlugin": (
            "swarmauri_plugin_repo_review.RepoReviewPlugin"
        ),
    }

    @classmethod
    def total_registry(cls) -> dict[str, str]:
        """
        Property: total_registry

        Aggregates all plugin registrations from first, second, and third-class
        registries.
        Provides a comprehensive mapping of resource paths to their
        corresponding external module paths.

        :return: A dictionary containing all registered plugins across all
            classifications.
        """
        aggregated_registry = {
            **cls.FIRST_CLASS_REGISTRY,
            **cls.SECOND_CLASS_REGISTRY,
            **cls.THIRD_CLASS_REGISTRY,
        }
        logger.debug("Aggregated total registry from all class registries.")
        return aggregated_registry

    @classmethod
    def add_to_registry(
        cls, class_type: str, resource_path: str, module_path: str
    ) -> None:
        """
        Add an entry to the appropriate registry.

        :param class_type: Type of the plugin ('first', 'second', 'third').
        :param resource_path: The resource path (e.g.,
            'swarmauri.llms.OpenAIModel').
        :param module_path: The external module path it maps to (e.g.,
            'external_repo.OpenAIModel').
        :raises ValueError: If class_type is invalid.
        """
        registry_map = {
            "first": cls.FIRST_CLASS_REGISTRY,
            "second": cls.SECOND_CLASS_REGISTRY,
            "third": cls.THIRD_CLASS_REGISTRY,
        }

        if class_type not in registry_map:
            logger.error(
                f"Invalid class type '{class_type}'. Must be 'first', "
                f"'second', or 'third'."
            )
            raise ValueError(
                f"Invalid class type '{class_type}'. Must be 'first', "
                f"'second', or 'third'."
            )

        registry = registry_map[class_type]

        if resource_path in registry:
            logger.debug(
                f"Resource path '{resource_path}' already exists in the "
                f"{class_type}-class registry. Skipping registration."
            )
            return

        # Add to the specific registry
        registry[resource_path] = module_path
        cls._KNOWN_GROUPS_CACHE = None
        logger.info(
            f"Added to {class_type}-class registry: {resource_path} -> "
            f"{module_path}"
        )

    @classmethod
    def remove_from_registry(cls, class_type: str, resource_path: str) -> None:
        """
        Remove an entry from the appropriate registry.

        :param class_type: Type of the plugin ('first', 'second', 'third').
        :param resource_path: The resource path to remove.
        :raises ValueError: If class_type is invalid.
        :raises KeyError: If resource_path does not exist in the specified
            registry.
        """
        registry_map = {
            "first": cls.FIRST_CLASS_REGISTRY,
            "second": cls.SECOND_CLASS_REGISTRY,
            "third": cls.THIRD_CLASS_REGISTRY,
        }

        if class_type not in registry_map:
            logger.error(
                f"Invalid class type '{class_type}'. Must be 'first', "
                f"'second', or 'third'."
            )
            raise ValueError(
                f"Invalid class type '{class_type}'. Must be 'first', "
                f"'second', or 'third'."
            )

        registry = registry_map[class_type]

        if resource_path not in registry:
            logger.error(
                f"Resource path '{resource_path}' does not exist in the "
                f"{class_type}-class registry."
            )
            raise KeyError(
                f"Resource path '{resource_path}' does not exist in the "
                f"{class_type}-class registry."
            )

        # Remove from the specific registry
        del registry[resource_path]
        cls._KNOWN_GROUPS_CACHE = None
        logger.info(
            f"Removed from {class_type}-class registry: {resource_path}"
        )

    @classmethod
    def list_registry(cls, class_type: str | None = None) -> dict[str, str]:
        """
        List all entries in a specific registry or the total registry.

        :param class_type: Type of the registry to list ('first', 'second',
            'third').
                           If None, lists the total registry.
        :return: A dictionary of resource_path to module_path.
        :raises ValueError: If class_type is invalid.
        """
        if class_type is None:
            logger.debug("Listing TOTAL registry.")
            return cls.total_registry()

        registry_map = {
            "first": cls.FIRST_CLASS_REGISTRY,
            "second": cls.SECOND_CLASS_REGISTRY,
            "third": cls.THIRD_CLASS_REGISTRY,
        }

        if class_type not in registry_map:
            logger.error(
                f"Invalid class type '{class_type}'. Must be 'first', "
                f"'second', or 'third'."
            )
            raise ValueError(
                f"Invalid class type '{class_type}'. Must be 'first', "
                f"'second', or 'third'."
            )

        logger.debug(f"Listing {class_type}-class registry.")
        return dict(registry_map[class_type])

    @classmethod
    def get_external_module_path(cls, resource_path: str) -> str | None:
        """
        Get the external module path for a given resource path.

        :param resource_path: Full resource path (e.g.,
            'swarmauri.llms.OpenAIModel').
        :return: External module path or None if not found.
        """
        module_path = cls.total_registry().get(resource_path)
        if module_path:
            logger.debug(
                f"Retrieved module path '{module_path}' for resource path "
                f"'{resource_path}'."
            )
        else:
            logger.debug(
                f"Resource path '{resource_path}' not found in TOTAL registry."
            )
        return module_path

    @classmethod
    def resource_exists(cls, resource_path: str) -> bool:
        """Check if a resource path is registered in any registry."""
        return resource_path in cls.total_registry()

    @classmethod
    def known_groups(cls) -> set[str]:
        """Return the set of entry point groups known to the registry."""
        if cls._KNOWN_GROUPS_CACHE is None:
            groups: set[str] = set()
            for registry in (
                cls.FIRST_CLASS_REGISTRY,
                cls.SECOND_CLASS_REGISTRY,
                cls.THIRD_CLASS_REGISTRY,
            ):
                for resource_path in registry.keys():
                    groups.add(".".join(resource_path.split(".")[:-1]))
            cls._KNOWN_GROUPS_CACHE = groups
        return cls._KNOWN_GROUPS_CACHE

    @classmethod
    def update_entry(
        cls, class_type: str, resource_path: str, new_module_path: str
    ) -> None:
        """
        Update an existing entry in the appropriate registry.

        :param class_type: Type of the plugin ('first', 'second', 'third').
        :param resource_path: The resource path to update.
        :param new_module_path: The new external module path to associate with
            the resource path.
        :raises ValueError: If class_type is invalid.
        :raises KeyError: If resource_path does not exist in the specified
            registry.
        """
        registry_map = {
            "first": cls.FIRST_CLASS_REGISTRY,
            "second": cls.SECOND_CLASS_REGISTRY,
            "third": cls.THIRD_CLASS_REGISTRY,
        }

        if class_type not in registry_map:
            logger.error(
                f"Invalid class type '{class_type}'. Must be 'first', "
                f"'second', or 'third'."
            )
            raise ValueError(
                f"Invalid class type '{class_type}'. Must be 'first', "
                f"'second', or 'third'."
            )

        registry = registry_map[class_type]

        if resource_path not in registry:
            logger.error(
                f"Resource path '{resource_path}' does not exist in the "
                f"{class_type}-class registry."
            )
            raise KeyError(
                f"Resource path '{resource_path}' does not exist in the "
                f"{class_type}-class registry."
            )

        old_module_path = registry[resource_path]
        registry[resource_path] = new_module_path
        logger.info(
            f"Updated {class_type}-class registry entry: {resource_path} "
            f"-> {new_module_path} (was: {old_module_path})"
        )

    @classmethod
    def delete_entry(cls, class_type: str, resource_path: str) -> None:
        """
        Delete an entry from the appropriate registry.

        :param class_type: Type of the plugin ('first', 'second', 'third').
        :param resource_path: The resource path to delete.
        :raises ValueError: If class_type is invalid.
        :raises KeyError: If resource_path does not exist in the specified
            registry.
        """
        cls.remove_from_registry(class_type, resource_path)

    @classmethod
    def list_all_registries(cls) -> dict[str, dict[str, str]]:
        """
        Lists all registries: first, second, third, and total.

        :return: A dictionary containing all registries.
        """
        logger.debug("Listing all registries.")
        return {
            "first": cls.list_registry("first"),
            "second": cls.list_registry("second"),
            "third": cls.list_registry("third"),
            "total": cls.total_registry(),
        }

    @classmethod
    def is_first_class(cls, entry_point: EntryPoint) -> bool:
        """
        Determines if the given plugin is a first-class citizen.

        :param entry_point: The entry point of the plugin.
        :return: True if first-class, False otherwise.
        """
        resource_path = f"{entry_point.group}.{entry_point.name}"
        is_first = resource_path in cls.FIRST_CLASS_REGISTRY
        logger.debug(
            f"Plugin '{entry_point.name}' is "
            f"{'first-class' if is_first else 'not first-class'}."
        )
        return is_first

    @classmethod
    def is_second_class(cls, entry_point: EntryPoint) -> bool:
        """
        Determines if the given plugin is a second-class citizen.

        :param entry_point: The entry point of the plugin.
        :return: True if second-class, False otherwise.
        """
        resource_path = f"{entry_point.group}.{entry_point.name}"
        is_second = resource_path in cls.SECOND_CLASS_REGISTRY
        logger.debug(
            f"Plugin '{entry_point.name}' is "
            f"{'second-class' if is_second else 'not second-class'}."
        )
        return is_second

    @classmethod
    def register_first_class_plugin(
        cls, entry_point: EntryPoint, module_path: str
    ):
        """
        Registers a first-class plugin.

        :param entry_point: The entry point of the plugin.
        :param module_path: The external module path of the plugin.
        """
        resource_path = f"{entry_point.group}.{entry_point.name}"
        cls.FIRST_CLASS_REGISTRY[resource_path] = module_path
        logger.info(
            f"Registered first-class plugin: {resource_path} -> {module_path}"
        )

    @classmethod
    def register_second_class_plugin(
        cls, entry_point: EntryPoint, module_path: str
    ):
        """
        Registers a second-class plugin.

        :param entry_point: The entry point of the plugin.
        :param module_path: The external module path of the plugin.
        """
        resource_path = f"{entry_point.group}.{entry_point.name}"
        cls.SECOND_CLASS_REGISTRY[resource_path] = module_path
        logger.info(
            f"Registered second-class plugin: {resource_path} -> {module_path}"
        )

    @classmethod
    def register_third_class_plugin(
        cls, entry_point: EntryPoint, module_path: str
    ):
        """
        Registers a third-class plugin.

        :param entry_point: The entry point of the plugin.
        :param module_path: The external module path of the plugin.
        """
        resource_path = f"{entry_point.group}.{entry_point.name}"
        cls.THIRD_CLASS_REGISTRY[resource_path] = module_path
        logger.info(
            f"Registered third-class plugin: {resource_path} -> {module_path}"
        )
