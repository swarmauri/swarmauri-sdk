"""Verify application-defined contexts with the installed default executor."""

import asyncio
from swarmauri_base.guardrails.GuardrailResult import GuardrailResult
from swarmauri_base.guardrails.ToolGuardrailContext import ToolGuardrailContext
from swarmauri_base.tools.ToolExecutionPolicy import ToolExecutionPolicy
from swarmauri_core.guardrails import IGuardrail
from swarmauri_toolexecutor_default import ToolExecutor


class Result(GuardrailResult):
    """Application-supplied decision."""


class Context(ToolGuardrailContext):
    """Application-supplied tool context."""


class Deny(IGuardrail):
    def evaluate(self, context):
        assert isinstance(context, Context)
        return Result(False, "blocked")


class Policy(ToolExecutionPolicy):
    tool_context_type = Context


class Executor(ToolExecutor):
    """Application-supplied executor."""


def test_application_policy():
    asyncio.run(_exercise_executor())


async def _exercise_executor():
    executor = Executor()
    assert executor.execute(lambda: 42, {}).value == 42
    assert (await executor.aexecute(lambda: 42, {})).value == 42
    guarded = Executor(policy=Policy(guardrails=[Deny()]))
    calls = []
    assert guarded.execute(lambda: calls.append(1), {}).status == "denied"
    assert (
        await guarded.aexecute(lambda: calls.append(2), {})
    ).status == "denied"
    assert not calls
    executor.close()
    guarded.close()
