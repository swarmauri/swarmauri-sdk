import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_base.guardrails.GuardrailResultBase import GuardrailResultBase

from swarmauri_base.tools.ToolExecutionPolicy import ToolExecutionPolicy
from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase

pytestmark = pytest.mark.unit


class Policy(IGuardrail):
    def evaluate(self, context):
        return GuardrailResultBase(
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


@pytest.mark.asyncio
async def test_unguarded_execution_does_not_construct_context(monkeypatch):
    def unexpected(*args, **kwargs):
        pytest.fail("Unguarded execution requested a context")

    monkeypatch.setattr(ToolExecutorBase, "_guard_context", unexpected)
    executor = ToolExecutorBase()
    assert executor.execute(lambda: 42, {}).value == 42
    assert (await executor.aexecute(lambda: 42, {})).value == 42


@pytest.mark.asyncio
async def test_output_only_guardrails_still_run():
    executor = ToolExecutorBase(
        policy=ToolExecutionPolicy(output_guardrails=[Policy()])
    )
    assert executor.execute(lambda: "blocked", {}).status == "denied"
    assert (await executor.aexecute(lambda: "blocked", {})).status == "denied"


@pytest.mark.asyncio
async def test_custom_policy_cannot_be_bypassed_by_empty_bindings():
    from swarmauri_base.guardrails import GuardrailDenied
    from swarmauri_standard.records.guardrails import GuardrailResult

    class Deny(ToolExecutionPolicy):
        def enforce_guardrails(self, context):
            raise GuardrailDenied(GuardrailResult(False, "blocked"))

    executor = ToolExecutorBase(policy=Deny())
    calls = []
    assert executor.execute(lambda: calls.append(1), {}).status == "denied"
    result = await executor.aexecute(lambda: calls.append(2), {})
    assert result.status == "denied"
    assert not calls
