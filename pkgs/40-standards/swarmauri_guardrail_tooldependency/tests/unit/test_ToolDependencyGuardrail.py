import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_tooldependency import ToolDependencyGuardrail

policy = ToolDependencyGuardrail(requires={"submit": ["read"]})


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "ToolDependencyGuardrail"
    assert policy.evaluate(
        GuardrailContext(
            "tool.execute",
            metadata={"completed_tools": ["read"], "tool_name": "submit"},
        )
    ).allowed
    assert not policy.evaluate(
        GuardrailContext(
            "tool.execute",
            metadata={"completed_tools": [], "tool_name": "submit"},
        )
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed
