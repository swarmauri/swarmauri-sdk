from pydantic import Field
from swarmauri_modelcapabilities_default import ModelCapabilities
import pytest
from swarmauri_base.guardrails import GuardrailDenied
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
)
from swarmauri_guard_default import Guard


class ReadOnly(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "read")


guard = Guard(guardrails=[ReadOnly()])


@pytest.mark.unit
@pytest.mark.asyncio
async def test_decisions():
    assert guard.resource == "Guard"
    assert await guard.aevaluate(GuardrailContext("read"))
    with pytest.raises(GuardrailDenied):
        await guard.aenforce(GuardrailContext("write"))
    with pytest.raises(GuardrailDenied):
        guard.enforce(GuardrailContext("write"))


@pytest.mark.unit
def test_override_claims_once_and_keeps_model_identity():
    from swarmauri_base.guardrails import GuardrailBase
    from swarmauri_base.models.ModelBase import ModelBase
    from swarmauri_core.guardrails import IModelGuardrailContext

    claims = []

    class Counting(GuardrailBase):
        def evaluate(self, context):
            assert isinstance(context, IModelGuardrailContext)
            return GuardrailResult(True)

        def claim(self, context):
            claims.append(context.model_name)

    class Parent(ModelBase):
        capabilities: ModelCapabilities = Field(
            default_factory=ModelCapabilities
        )

        def predict(self, text):
            return text

    class Child(Parent):
        def predict(self, text):
            return super().predict(text)

    policy = Guard(guardrails=[Counting()])
    model = Child(name="local", guard=policy)
    assert model.predict("ok") == "ok"
    assert claims == ["local"]
    with pytest.raises(ValueError):
        Child(guard=policy, guardrails=[ReadOnly()])


@pytest.mark.unit
def test_preflight_blocks_all_quota_claims():
    from swarmauri_base.guardrails import GuardrailBase

    class Quota(GuardrailBase):
        def evaluate(self, context):
            return GuardrailResult(True)

        def claim(self, context):
            pytest.fail("quota claimed before the final decision")

    policy = Guard(guardrails=[Quota(), ReadOnly()])
    with pytest.raises(GuardrailDenied):
        policy.enforce(GuardrailContext("write"))
