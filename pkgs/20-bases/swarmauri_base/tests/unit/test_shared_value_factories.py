"""Shared values keep their existing discovery keys across providers."""

from importlib.metadata import distribution
import pytest
from swarmauri_base._record_factory import record_factory

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "group,name",
    [
        ("swarmauri.key_summaries", "KeySummary"),
        ("swarmauri.key_version_info", "KeyVersionInfo"),
        ("swarmauri.key_descriptors", "KeyDescriptor"),
        ("swarmauri.key_summary_pages", "KeySummaryPage"),
        ("swarmauri.crypto_key_refs", "CryptoKeyRef"),
        ("swarmauri.aead_ciphertexts", "AEADCiphertext"),
        ("swarmauri.wrapped_keys", "WrappedKey"),
        ("swarmauri.guardrail_contexts", "GuardrailContext"),
        ("swarmauri.guardrail_results", "GuardrailResult"),
        ("swarmauri.agent_guardrail_contexts", "AgentGuardrailContext"),
        ("swarmauri.tool_guardrail_contexts", "ToolGuardrailContext"),
        ("swarmauri.model_guardrail_contexts", "ModelGuardrailContext"),
        (
            "swarmauri.model_provider_guardrail_contexts",
            "ModelProviderGuardrailContext",
        ),
        ("swarmauri.pipeline_guardrail_contexts", "PipelineGuardrailContext"),
        ("swarmauri.workflow_guardrail_contexts", "WorkflowGuardrailContext"),
        ("swarmauri.artifacts", "Artifact"),
        ("swarmauri.provenance_manifests", "ProvenanceManifest"),
        ("swarmauri.signed_artifacts", "SignedArtifact"),
        ("swarmauri.provenance_capabilities", "ProvenanceCapabilities"),
        ("swarmauri.verification_policies", "VerificationPolicy"),
        ("swarmauri.verification_results", "VerificationResult"),
        ("swarmauri.signatures", "Signature"),
        ("swarmauri.sign_intents", "SignIntent"),
        ("swarmauri.verify_intents", "VerifyIntent"),
        ("swarmauri.model_capabilities", "ModelCapabilities"),
        ("swarmauri.embedding_requests", "EmbeddingRequest"),
        ("swarmauri.embedding_results", "EmbeddingResult"),
        ("swarmauri.generation_requests", "GenerationRequest"),
        ("swarmauri.generation_results", "GenerationResult"),
        ("swarmauri.live_capabilities", "LiveCapabilities"),
        ("swarmauri.live_configs", "LiveConfig"),
        ("swarmauri.proposed_tool_calls", "ProposedToolCall"),
        ("swarmauri.tool_steps", "ToolStep"),
        ("swarmauri.tool_step_results", "ToolStepResult"),
        ("swarmauri.experiment_plans", "ExperimentPlan"),
        ("swarmauri.experiment_results", "ExperimentResult"),
        ("swarmauri.holdout_results", "HoldoutResult"),
    ],
)
def test_shared_value_factory(group, name):
    (entry,) = distribution("swarmauri-base").entry_points.select(
        group=group, name=name
    )
    cls = entry.load()
    (base,) = cls.__bases__
    assert record_factory(base, group) is cls
