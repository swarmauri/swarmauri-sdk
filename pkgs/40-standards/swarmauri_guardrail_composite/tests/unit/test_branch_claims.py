import pytest
from swarmauri_base.guardrails import GuardrailBase, GuardrailDenied, enforce
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
)
from swarmauri_guardrail_any import AnyGuardrail
from swarmauri_guardrail_composite import CompositeGuardrail
from swarmauri_guardrail_conditional import ConditionalGuardrail


@pytest.mark.unit
def test_nested_branches_charge_only_after_unanimous_admission():
    claims = []
    evaluations = []

    class Counter(GuardrailBase):
        def evaluate(self, context):
            evaluations.append(self.name)
            return GuardrailResult(self.name != "deny")

        def claim(self, context):
            claims.append(self.name)

    choice = AnyGuardrail(
        guardrails=[
            Counter(name="deny"),
            Counter(name="first"),
            Counter(name="second"),
        ]
    )
    branch = ConditionalGuardrail(
        condition=Counter(name="check"),
        then=choice,
        otherwise=Counter(name="unused"),
    )
    ctx = GuardrailContext("submit")
    with pytest.raises(GuardrailDenied):
        enforce(
            CompositeGuardrail(guardrails=[branch, Counter(name="deny")]), ctx
        )
    assert claims == []
    evaluations.clear()
    enforce(CompositeGuardrail(guardrails=[branch]), ctx)
    assert evaluations == ["check", "deny", "first"]
    assert claims == ["first"]
