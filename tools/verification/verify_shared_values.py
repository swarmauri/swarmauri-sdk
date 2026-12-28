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
    assert len(expected) == 66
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
    print("66 shared values and two interchangeable model variants verified.")


if __name__ == "__main__":
    verify()
