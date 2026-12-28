import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_composite import CompositeGuardrail
from swarmauri_guardrail_default import Guardrail

pytestmark = pytest.mark.unit


class Broken(IGuardrail):
    def evaluate(self, context):
        raise RuntimeError("unexpected evaluation")


def test_short_circuit_and_errors():
    ctx = GuardrailContext("read")
    deny = Guardrail()
    assert not CompositeGuardrail(guardrails=[deny, Broken()]).evaluate(ctx)
    with pytest.raises(RuntimeError):
        CompositeGuardrail(guardrails=[Broken(), deny]).evaluate(ctx)
    with pytest.raises(ValueError):
        CompositeGuardrail(guardrails=[])
    with pytest.raises(ValueError):
        CompositeGuardrail(guardrails=[{"type": "Unknown"}])


def test_nested_round_trip():
    child = Guardrail(allowed_operations=["read"])
    policy = CompositeGuardrail(
        guardrails=[child, CompositeGuardrail(guardrails=[child])]
    )
    restored = CompositeGuardrail.model_validate_json(policy.model_dump_json())
    assert restored.evaluate(GuardrailContext("read"))
    assert not restored.evaluate(GuardrailContext("write"))


def test_composed_checks_do_not_reserve():
    from swarmauri_guardrail_cost import CostGuardrail

    cost = CostGuardrail(budget="10")
    policy = CompositeGuardrail(
        guardrails=[cost, Guardrail(allowed_operations=["predict"])]
    )
    data = {"currency": "USD", "estimated_cost": "8"}
    assert not policy.evaluate(GuardrailContext("write", metadata=data))
    assert policy.evaluate(GuardrailContext("predict", metadata=data))
    assert cost.remaining_budget() == 10
    token = cost.reserve("8")
    restored = CompositeGuardrail.model_validate_json(policy.model_dump_json())
    assert not restored.evaluate(GuardrailContext("predict", metadata=data))
    cost.release(token)


def test_denied_composite_does_not_consume_rate_limit():
    from swarmauri_base.guardrails import GuardrailDenied, enforce
    from swarmauri_guardrail_ratelimit import RateLimitGuardrail

    rate = RateLimitGuardrail(capacity=1, refill_rate=0)
    policy = CompositeGuardrail(
        guardrails=[rate, Guardrail(allowed_operations=["read"])]
    )
    with pytest.raises(GuardrailDenied):
        enforce(policy, GuardrailContext("write"))
    enforce(policy, GuardrailContext("read"))
    with pytest.raises(GuardrailDenied):
        enforce(policy, GuardrailContext("read"))
