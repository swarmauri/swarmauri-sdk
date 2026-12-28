"""Verify shared values with only the facade and two installed model variants."""

from importlib import import_module
from importlib.metadata import distribution, entry_points
from importlib.util import find_spec

from swarmauri.interface_registry import InterfaceRegistry
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry
from swarmauri_base.models import GenerationRequest, GenerationResult
from swarmauri_base.models.TextGenerationModelBase import TextGenerationModelBase
from swarmauri_model_replay import ReplayModel
from swarmauri_model_simulated import SimulatedModel


def verify() -> None:
    if find_spec("swarmauri_standard") is not None:
        raise RuntimeError("Use a clean environment without swarmauri_standard")
    from pydantic import BaseModel
    from swarmauri_base.ComponentBase import ComponentBase

    expected = {
        "swarmauri.aead_ciphertexts": ("crypto", "AEADCiphertext"),
        "swarmauri.agent_guardrail_contexts": ("guardrails", "AgentGuardrailContext"),
        "swarmauri.artifacts": ("provenance", "Artifact"),
        "swarmauri.crypto_key_refs": ("crypto", "CryptoKeyRef"),
        "swarmauri.embedding_requests": ("models", "EmbeddingRequest"),
        "swarmauri.embedding_results": ("models", "EmbeddingResult"),
        "swarmauri.experiment_plans": ("experiments", "ExperimentPlan"),
        "swarmauri.experiment_results": ("experiments", "ExperimentResult"),
        "swarmauri.generation_requests": ("models", "GenerationRequest"),
        "swarmauri.generation_results": ("models", "GenerationResult"),
        "swarmauri.guardrail_contexts": ("guardrails", "GuardrailContext"),
        "swarmauri.guardrail_results": ("guardrails", "GuardrailResult"),
        "swarmauri.holdout_results": ("experiments", "HoldoutResult"),
        "swarmauri.key_descriptors": ("crypto", "KeyDescriptor"),
        "swarmauri.key_summaries": ("crypto", "KeySummary"),
        "swarmauri.key_summary_pages": ("crypto", "KeySummaryPage"),
        "swarmauri.key_version_info": ("crypto", "KeyVersionInfo"),
        "swarmauri.live_capabilities": ("live_models", "LiveCapabilities"),
        "swarmauri.live_configs": ("live_models", "LiveConfig"),
        "swarmauri.model_capabilities": ("models", "ModelCapabilities"),
        "swarmauri.model_guardrail_contexts": ("guardrails", "ModelGuardrailContext"),
        "swarmauri.model_provider_guardrail_contexts": (
            "guardrails",
            "ModelProviderGuardrailContext",
        ),
        "swarmauri.pipeline_guardrail_contexts": (
            "guardrails",
            "PipelineGuardrailContext",
        ),
        "swarmauri.proposed_tool_calls": ("tool_llms", "ProposedToolCall"),
        "swarmauri.provenance_capabilities": ("provenance", "ProvenanceCapabilities"),
        "swarmauri.provenance_manifests": ("provenance", "ProvenanceManifest"),
        "swarmauri.sign_intents": ("signing", "SignIntent"),
        "swarmauri.signatures": ("signing", "Signature"),
        "swarmauri.signed_artifacts": ("provenance", "SignedArtifact"),
        "swarmauri.tool_guardrail_contexts": ("guardrails", "ToolGuardrailContext"),
        "swarmauri.tool_step_results": ("tool_llms", "ToolStepResult"),
        "swarmauri.tool_steps": ("tool_llms", "ToolStep"),
        "swarmauri.verification_policies": ("provenance", "VerificationPolicy"),
        "swarmauri.verification_results": ("provenance", "VerificationResult"),
        "swarmauri.verify_intents": ("signing", "VerifyIntent"),
        "swarmauri.workflow_guardrail_contexts": (
            "guardrails",
            "WorkflowGuardrailContext",
        ),
        "swarmauri.wrapped_keys": ("crypto", "WrappedKey"),
    }
    expected.update(
        {
            "swarmauri.credential_refs": ("credential_use", "CredentialRef"),
            "swarmauri.credential_targets": ("credential_use", "CredentialTarget"),
            "swarmauri.credential_requests": ("credential_use", "CredentialRequest"),
            "swarmauri.credential_use_results": (
                "credential_use",
                "CredentialUseResult",
            ),
            "swarmauri.vault_statuses": ("credential_use", "VaultStatus"),
            "swarmauri.decisions": ("decisions", "Decision"),
            "swarmauri.decision_observations": ("decisions", "DecisionObservation"),
            "swarmauri.pending_interactions": ("decisions", "PendingInteraction"),
            "swarmauri.grants": ("delegation", "Grant"),
            "swarmauri.delegated_credentials": ("delegation", "DelegatedCredential"),
            "swarmauri.execution_capabilities": ("executions", "ExecutionCapabilities"),
            "swarmauri.execution_snapshots": ("executions", "ExecutionSnapshot"),
            "swarmauri.driver_steps": ("executions", "DriverStep"),
            "swarmauri.intents": ("intents", "Intent"),
            "swarmauri.invocation_contexts": ("invocations", "InvocationContext"),
            "swarmauri.edge_authorization_bindings": (
                "invocations",
                "EdgeAuthorizationBinding",
            ),
            "swarmauri.invocation_requests": ("invocations", "InvocationRequest"),
            "swarmauri.invocation_results": ("invocations", "InvocationResult"),
            "swarmauri.permission_records": ("permissions", "Permission"),
            "swarmauri.authorization_decisions": (
                "permissions",
                "AuthorizationDecision",
            ),
            "swarmauri.http_parts": ("pop", "HttpParts"),
            "swarmauri.cnf_bindings": ("pop", "CnfBinding"),
            "swarmauri.pop_verify_policies": ("pop", "PoPVerifyPolicy"),
            "swarmauri.run_checkpoints": ("run_stores", "RunCheckpoint"),
            "swarmauri.task_records": ("tasks", "TaskRecord"),
            "swarmauri.node_definitions": ("workflows", "NodeDefinition"),
            "swarmauri.edge_definitions": ("workflows", "EdgeDefinition"),
            "swarmauri.graph_definitions": ("workflows", "GraphDefinition"),
            "swarmauri.service_bindings": ("workflows", "ServiceBinding"),
        }
    )
    expected.update(
        {
            "swarmauri.benchmark_plans": ("benchmarks", "BenchmarkPlan"),
            "swarmauri.benchmark_reports": ("benchmarks", "BenchmarkReport"),
            "swarmauri.billing_product_refs": ("billing", "ProductRef"),
            "swarmauri.billing_price_refs": ("billing", "PriceRef"),
            "swarmauri.billing_checkout_intent_refs": ("billing", "CheckoutIntentRef"),
            "swarmauri.billing_payment_refs": ("billing", "PaymentRef"),
            "swarmauri.billing_customer_refs": ("billing", "CustomerRef"),
            "swarmauri.billing_payment_method_refs": ("billing", "PaymentMethodRef"),
            "swarmauri.billing_balance_refs": ("billing", "BalanceRef"),
            "swarmauri.billing_webhook_event_refs": ("billing", "WebhookEventRef"),
            "swarmauri.billing_product_specs": ("billing", "ProductSpec"),
            "swarmauri.billing_price_specs": ("billing", "PriceSpec"),
            "swarmauri.billing_checkout_requests": ("billing", "CheckoutRequest"),
            "swarmauri.billing_payment_intent_requests": (
                "billing",
                "PaymentIntentRequest",
            ),
            "swarmauri.billing_subscription_item_specs": (
                "billing",
                "SubscriptionItemSpec",
            ),
            "swarmauri.billing_subscription_specs": ("billing", "SubscriptionSpec"),
            "swarmauri.billing_invoice_line_item_specs": (
                "billing",
                "InvoiceLineItemSpec",
            ),
            "swarmauri.billing_invoice_specs": ("billing", "InvoiceSpec"),
            "swarmauri.billing_split_entry_specs": ("billing", "SplitEntrySpec"),
            "swarmauri.billing_split_specs": ("billing", "SplitSpec"),
            "swarmauri.billing_refund_requests": ("billing", "RefundRequest"),
            "swarmauri.billing_customer_specs": ("billing", "CustomerSpec"),
            "swarmauri.billing_payment_method_specs": ("billing", "PaymentMethodSpec"),
            "swarmauri.billing_payout_requests": ("billing", "PayoutRequest"),
            "swarmauri.billing_transfer_requests": ("billing", "TransferRequest"),
            "swarmauri.billing_report_requests": ("billing", "ReportRequest"),
            "swarmauri.billing_coupon_specs": ("billing", "CouponSpec"),
            "swarmauri.billing_promotion_specs": ("billing", "PromotionSpec"),
            "swarmauri.compaction_plans": ("conversations", "CompactionPlan"),
            "swarmauri.subject_refs": ("evaluator_results", "SubjectRef"),
            "swarmauri.evaluation_contexts": ("evaluator_results", "EvaluationContext"),
            "swarmauri.expectations": ("evaluator_results", "Expectation"),
            "swarmauri.evidence": ("evaluator_results", "Evidence"),
            "swarmauri.evaluation_observations": (
                "evaluator_results",
                "EvaluationObservation",
            ),
            "swarmauri.findings": ("evaluator_results", "Finding"),
            "swarmauri.check_results": ("evaluator_results", "CheckResult"),
            "swarmauri.evaluation_results": ("evaluator_results", "EvaluationResult"),
            "swarmauri.geo_points": ("geo_stores", "GeoPoint"),
            "swarmauri.geo_bounds": ("geo_stores", "GeoBounds"),
            "swarmauri.geo_records": ("geo_stores", "GeoRecord"),
            "swarmauri.geo_hits": ("geo_stores", "GeoHit"),
            "swarmauri.image_artifacts": ("image_gens", "ImageArtifact"),
            "swarmauri.key_specs": ("key_providers", "KeySpec"),
            "swarmauri.measurement_results": ("measurements", "MeasurementResult"),
            "swarmauri.confusion_matrices": ("measurements", "ConfusionMatrix"),
            "swarmauri.observations": ("measurements", "Observation"),
            "swarmauri.recipient_infos": ("mre_crypto", "RecipientInfo"),
            "swarmauri.multi_recipient_envelopes": (
                "mre_crypto",
                "MultiRecipientEnvelope",
            ),
            "swarmauri.process_requests": ("processes", "ProcessRequest"),
            "swarmauri.process_handles": ("processes", "ProcessHandle"),
            "swarmauri.process_events": ("processes", "ProcessEvent"),
            "swarmauri.process_outputs": ("processes", "ProcessOutput"),
            "swarmauri.stored_images": ("image_stores", "StoredImage"),
            "swarmauri.tool_definitions": ("tools", "ToolDefinition"),
            "swarmauri.transport_capabilities": ("transports", "TransportCapabilities"),
        }
    )
    assert len(expected) == 121
    for group, (domain, name) in expected.items():
        cls = getattr(import_module(f"swarmauri_base.{domain}"), name)
        assert issubclass(cls, BaseModel) and not issubclass(cls, ComponentBase)
        assert not entry_points(group=group)
        assert f"{group}.{name}" not in PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY
        assert group not in InterfaceRegistry.INTERFACE_REGISTRY

    request = GenerationRequest("check", max_tokens=16)
    variants: tuple[TextGenerationModelBase, ...] = (
        SimulatedModel(),
        ReplayModel(records={"check": "fixture"}),
    )
    for model, output, package in zip(
        variants,
        ("simulated", "fixture"),
        ("swarmauri-model-simulated", "swarmauri-model-replay"),
        strict=True,
    ):
        (point,) = distribution(package).entry_points.select(
            group="swarmauri.models", name=type(model).__name__
        )
        assert point.load() is type(model)
        assert isinstance(model, TextGenerationModelBase)
        result = model.generate(request)
        assert isinstance(result, GenerationResult)
        assert result.text == output
        assert GenerationResult(**result.to_payload()) == result
    print("121 shared values and two interchangeable model variants verified.")


if __name__ == "__main__":
    verify()
