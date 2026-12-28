import pytest
from swarmauri_core import guardrails


@pytest.mark.unit
@pytest.mark.parametrize(
    "name",
    [
        "AgentGuardrailContext",
        "ToolGuardrailContext",
        "ModelGuardrailContext",
        "ModelProviderGuardrailContext",
        "PipelineGuardrailContext",
        "WorkflowGuardrailContext",
    ],
)
def test_specialized_context_extends_common_contract(name):
    interface = getattr(guardrails, "I" + name)
    assert interface.__bases__ == (guardrails.IGuardrailContext,)
    assert interface.__abstractmethods__ == {"to_payload", "revised"}
