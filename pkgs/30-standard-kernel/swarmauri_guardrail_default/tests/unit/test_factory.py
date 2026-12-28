"""Check unique factory discovery for the domain contracts."""

from importlib.metadata import distribution
from swarmauri_base._record_factory import record_factory


def test_default_factories():
    package = distribution("swarmauri_guardrail_default")
    assert package.version == "0.1.1"
    expected = {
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
    }
    for group, names in expected.items():
        for name in names:
            (entry,) = package.entry_points.select(group=group, name=name)
            cls = entry.load()
            (base,) = cls.__bases__
            assert record_factory(base, group) is cls
