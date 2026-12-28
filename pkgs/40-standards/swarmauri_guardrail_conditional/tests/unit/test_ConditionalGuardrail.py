import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
)
from swarmauri_guardrail_conditional import ConditionalGuardrail


class Matches(IGuardrail):
    def __init__(self, name):
        self.name = name

    def evaluate(self, context):
        return GuardrailResult(context.operation == self.name)


policy = ConditionalGuardrail(condition=Matches("read"), then=Matches("read"))


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "ConditionalGuardrail"
    assert policy.evaluate(GuardrailContext("read")).allowed
    assert not policy.evaluate(GuardrailContext("write")).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_alternative():
    alternate = ConditionalGuardrail(
        condition=Matches("a"), then=Matches("a"), otherwise=Matches("b")
    )
    assert alternate.evaluate(GuardrailContext("b"))
