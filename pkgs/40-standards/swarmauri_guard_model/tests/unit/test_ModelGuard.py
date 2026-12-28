import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
    ModelGuardrailContext,
)
from swarmauri_guard_model import ModelGuard


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "predict")


policy = ModelGuard(model_names=["local"], guardrails=[Check()])


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guard"
    assert policy.type == "ModelGuard"
    assert policy.evaluate(
        ModelGuardrailContext("predict", model_name="local")
    ).allowed
    assert not policy.evaluate(
        ModelGuardrailContext("predict", model_name="other")
    ).allowed


@pytest.mark.unit
def test_missing_context_is_denied():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_child_denial():
    from swarmauri_base.guardrails import GuardrailDenied

    with pytest.raises(GuardrailDenied):
        policy.enforce(ModelGuardrailContext("unexpected", model_name="local"))
