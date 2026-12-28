"""The retired providers must retain exactly one factory for each public key."""

from importlib.metadata import distribution

from swarmauri_base._record_factory import record_factory


def test_record_discovery():
    expected = {
        "swarmauri.key_summaries": ["KeySummary"],
        "swarmauri.key_version_info": ["KeyVersionInfo"],
        "swarmauri.key_descriptors": ["KeyDescriptor"],
        "swarmauri.key_summary_pages": ["KeySummaryPage"],
        "swarmauri.crypto_key_refs": ["CryptoKeyRef"],
        "swarmauri.aead_ciphertexts": ["AEADCiphertext"],
        "swarmauri.wrapped_keys": ["WrappedKey"],
        "swarmauri.guardrail_contexts": ["GuardrailContext"],
        "swarmauri.guardrail_results": ["GuardrailResult"],
        "swarmauri.agent_guardrail_contexts": ["AgentGuardrailContext"],
        "swarmauri.tool_guardrail_contexts": ["ToolGuardrailContext"],
        "swarmauri.model_guardrail_contexts": ["ModelGuardrailContext"],
        "swarmauri.model_provider_guardrail_contexts": [
            "ModelProviderGuardrailContext"
        ],
        "swarmauri.pipeline_guardrail_contexts": ["PipelineGuardrailContext"],
        "swarmauri.workflow_guardrail_contexts": ["WorkflowGuardrailContext"],
        "swarmauri.artifacts": ["Artifact"],
        "swarmauri.provenance_manifests": ["ProvenanceManifest"],
        "swarmauri.signed_artifacts": ["SignedArtifact"],
        "swarmauri.provenance_capabilities": ["ProvenanceCapabilities"],
        "swarmauri.verification_policies": ["VerificationPolicy"],
        "swarmauri.verification_results": ["VerificationResult"],
        "swarmauri.signatures": ["Signature"],
        "swarmauri.sign_intents": ["SignIntent"],
        "swarmauri.verify_intents": ["VerifyIntent"],
    }
    entries = [
        ep
        for ep in distribution("swarmauri-standard").entry_points
        if ep.module.startswith("swarmauri_standard.records.")
    ]
    assert len(entries) == 24
    assert {(ep.group, ep.name) for ep in entries} == {
        (group, name) for group, names in expected.items() for name in names
    }
    for entry in entries:
        cls = entry.load()
        (base,) = cls.__bases__
        assert record_factory(base, entry.group) is cls
