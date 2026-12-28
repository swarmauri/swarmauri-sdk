import pytest

from swarmauri_core.guardrails import (
    AgentGuardrailContext,
    GuardrailContext,
    ToolGuardrailContext,
)


@pytest.mark.unit
def test_authoritative_context_fields():
    ctx = ToolGuardrailContext(
        "tool.execute", tool_name="actual", metadata={"tool_name": "other"}
    )
    assert isinstance(ctx, GuardrailContext)
    assert ctx.metadata["tool_name"] == "actual"
    step = AgentGuardrailContext(
        "agent.step", iteration=2, metadata={"iteration": 1}
    )
    assert step.metadata["iteration"] == 2
