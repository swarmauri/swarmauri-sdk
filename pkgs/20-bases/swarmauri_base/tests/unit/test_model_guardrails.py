from pydantic import Field
from swarmauri_modelcapabilities_default import ModelCapabilities
import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_base.guardrails.GuardrailResultBase import GuardrailResultBase

from swarmauri_base.guardrails import GuardrailDenied
from swarmauri_base.models.ModelBase import ModelBase

pytestmark = pytest.mark.unit


class Policy(IGuardrail):
    def evaluate(self, context):
        return GuardrailResultBase(
            context.input != "deny"
            and context.output != "blocked"
            and context.metadata.get("tool_name") != "forbidden"
        )


class Model(ModelBase):
    capabilities: ModelCapabilities = Field(default_factory=ModelCapabilities)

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
    adapter = Model(guardrails=[Policy()], output_guardrails=[Policy()])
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
