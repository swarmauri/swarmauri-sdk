import pytest
from swarmauri_core.guardrails import GuardrailResult, IGuardrail

from swarmauri_base.guardrails import GuardrailDenied
from swarmauri_base.models.ModelBase import ModelBase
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


class Model(ModelBase):
    def predict(self, text):
        assert text != "deny"
        return text

    async def apredict(self, text):
        return self.predict(text)

    def batch(self, items):
        return items

    async def abatch(self, items):
        return items

    async def astream(self, text):
        yield self.predict(text)


@pytest.mark.asyncio
async def test_model_admission():
    adapter = Model().with_guardrail(Policy(), output_guardrail=Policy())
    assert (
        adapter.predict("ok", guardrail_metadata={"input_tokens": 1}) == "ok"
    )
    assert adapter.batch(["ok"]) == ["ok"]
    assert await adapter.abatch(["ok"]) == ["ok"]
    with pytest.raises(GuardrailDenied):
        adapter.predict("deny")
    with pytest.raises(GuardrailDenied):
        await adapter.apredict("deny")
    with pytest.raises(GuardrailDenied):
        await adapter.apredict("blocked")
    with pytest.raises(GuardrailDenied):
        await anext(adapter.astream("blocked"))


@pytest.mark.asyncio
async def test_both_tool_paths():
    executor = ToolExecutorBase(policy=ToolExecutionPolicy(guardrail=Policy()))

    def forbidden():
        pytest.fail("guardrail bypass")

    assert executor.execute(forbidden, {}).status == "denied"
    assert (await executor.aexecute(forbidden, {})).status == "denied"
    assert executor.execute(lambda: 42, {}).value == 42
    assert (await executor.aexecute(lambda: 42, {})).value == 42
