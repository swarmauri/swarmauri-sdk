import pytest
from swarmauri_core.guardrails import GuardrailResult, IGuardrail

from swarmauri_base.tools.ToolExecutionPolicy import ToolExecutionPolicy
from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase

pytestmark = pytest.mark.unit


class Policy(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(
            context.input != "deny"
            and context.output != "blocked"
            and context.metadata.get("tool_name") != "forbidden"
        )


@pytest.mark.asyncio
async def test_both_tool_paths():
    executor = ToolExecutorBase(
        policy=ToolExecutionPolicy(guardrails=[Policy()])
    )

    def forbidden():
        pytest.fail("guardrail bypass")

    assert executor.execute(forbidden, {}).status == "denied"
    assert (await executor.aexecute(forbidden, {})).status == "denied"
    assert executor.execute(lambda: 42, {}).value == 42
    assert (await executor.aexecute(lambda: 42, {})).value == 42
