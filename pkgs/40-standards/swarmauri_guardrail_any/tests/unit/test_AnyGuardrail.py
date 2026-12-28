import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
)
from swarmauri_guardrail_any import AnyGuardrail


class Matches(IGuardrail):
    def __init__(self, name):
        self.name = name

    def evaluate(self, context):
        return GuardrailResult(context.operation == self.name)


policy = AnyGuardrail(guardrails=[Matches("read"), Matches("list")])


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "AnyGuardrail"
    assert policy.evaluate(GuardrailContext("list")).allowed
    assert not policy.evaluate(GuardrailContext("write")).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_only_selected_claims():
    from swarmauri_base.guardrails import GuardrailBase, enforce

    seen = []

    class Counter(GuardrailBase):
        def evaluate(self, context):
            return GuardrailResult(True)

        def claim(self, context):
            seen.append(self.name)

    enforce(
        AnyGuardrail(guardrails=[Counter(name="a"), Counter(name="b")]),
        GuardrailContext("x"),
    )
    assert seen == ["a"]
