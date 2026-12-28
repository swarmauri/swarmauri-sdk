import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_toolpermission import ToolPermissionGuardrail

pytestmark = pytest.mark.unit


def test_round_trip_and_boundary():
    policy = ToolPermissionGuardrail(allowed_tools=["search"])
    restored = ToolPermissionGuardrail.model_validate_json(
        policy.model_dump_json()
    )
    assert restored.resource == "Guardrail"
    assert restored.evaluate(
        GuardrailContext("tool.execute", metadata={"tool_name": "search"})
    )
    assert not restored.evaluate(
        GuardrailContext("tool.execute", metadata={"tool_name": "delete"})
    )


def test_executor_cannot_override_actual_tool():
    from swarmauri_base.tools.ToolExecutionPolicy import ToolExecutionPolicy
    from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase

    policy = ToolPermissionGuardrail(
        allowed_tools=["read", "delete"], denied_tools=["delete"]
    )
    executor = ToolExecutorBase(
        policy=ToolExecutionPolicy(guardrails=[policy])
    )

    def delete():
        pytest.fail("denied tool ran")

    assert (
        executor.execute(delete, {}, context={"tool_name": "read"}).status
        == "denied"
    )
