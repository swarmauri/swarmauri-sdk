import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
    ModelProviderGuardrailContext,
)
from swarmauri_guard_modelprovider import ModelProviderGuard


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(
            context.operation == "provider.prepare_connection"
        )


policy = ModelProviderGuard(provider_names=["local"], guardrails=[Check()])


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guard"
    assert policy.type == "ModelProviderGuard"
    assert policy.evaluate(
        ModelProviderGuardrailContext(
            "provider.prepare_connection",
            provider_name="local",
            capability="chat",
        )
    ).allowed
    assert not policy.evaluate(
        ModelProviderGuardrailContext(
            "provider.prepare_connection",
            provider_name="other",
            capability="chat",
        )
    ).allowed


@pytest.mark.unit
def test_missing_context_is_denied():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_child_denial():
    from swarmauri_base.guardrails import GuardrailDenied

    with pytest.raises(GuardrailDenied):
        policy.enforce(
            ModelProviderGuardrailContext(
                "unexpected", provider_name="local", capability="chat"
            )
        )
