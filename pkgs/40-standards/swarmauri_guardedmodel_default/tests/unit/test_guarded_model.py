import pytest
from swarmauri_base.guardrails import GuardrailDenied
from swarmauri_base.models.ModelBase import ModelBase
from swarmauri_core.guarded_models import IGuardedModel
from swarmauri_core.guardrails import GuardrailResult, IGuardrail
from swarmauri_guardedmodel_default import GuardedModel
from swarmauri_guardrail_content import ContentGuardrail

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
    adapter = GuardedModel(
        model=Model(), guardrail=Policy(), output_guardrail=Policy()
    )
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


def test_identity_and_stream_denial():
    class Provider(Model):
        def stream(self, prompt):
            yield "priv"
            yield "ate"

    model = Provider(name="example", api_key="secret")
    guard = ContentGuardrail(blocked_terms=["private"])
    wrapped = GuardedModel(
        model=model, guardrail=guard, output_guardrail=guard
    )
    assert isinstance(wrapped, IGuardedModel)
    assert wrapped.name == model.name
    assert wrapped.capabilities is model.capabilities
    assert wrapped.provider is model.provider
    assert wrapped.resource == "GuardedModel"
    assert "model" not in wrapped.model_dump()
    stream = wrapped.stream("ok")
    assert next(stream) == "priv"
    with pytest.raises(GuardrailDenied):
        next(stream)
