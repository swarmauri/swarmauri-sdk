import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
)
from swarmauri_guardrail_not import NotGuardrail


class Matches(IGuardrail):
    def __init__(self, name):
        self.name = name

    def evaluate(self, context):
        return GuardrailResult(context.operation == self.name)


policy = NotGuardrail(guardrail=Matches("write"))


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "NotGuardrail"
    assert policy.evaluate(GuardrailContext("read")).allowed
    assert not policy.evaluate(GuardrailContext("write")).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert policy.evaluate(GuardrailContext("unbound")).allowed
