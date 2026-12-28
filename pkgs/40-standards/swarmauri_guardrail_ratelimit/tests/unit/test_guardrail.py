import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_ratelimit import RateLimitGuardrail

pytestmark = pytest.mark.unit


def test_round_trip_and_boundary():
    policy = RateLimitGuardrail(capacity=1, refill_rate=0.0)
    restored = RateLimitGuardrail.model_validate_json(policy.model_dump_json())
    assert restored.resource == "Guardrail"
    assert restored.evaluate(
        GuardrailContext("tool.execute", metadata={"units": 1})
    )
    assert not restored.evaluate(
        GuardrailContext("tool.execute", metadata={"units": 2})
    )


def test_concurrent_admission():
    from concurrent.futures import ThreadPoolExecutor

    from swarmauri_base.guardrails import GuardrailDenied, enforce

    guard = RateLimitGuardrail(capacity=4, refill_rate=0)
    ctx = GuardrailContext("predict")
    for _ in range(10):
        assert guard.evaluate(ctx)

    def attempt(_):
        try:
            enforce(guard, ctx)
            return 1
        except GuardrailDenied:
            return 0

    with ThreadPoolExecutor(max_workers=8) as pool:
        assert sum(pool.map(attempt, range(32))) == 4
    assert not guard.evaluate(ctx)
