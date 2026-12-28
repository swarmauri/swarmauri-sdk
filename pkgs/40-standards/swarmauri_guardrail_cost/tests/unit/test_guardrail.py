import time
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal

import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_cost import CostGuardrail

pytestmark = pytest.mark.unit


def context(estimate, currency="USD"):
    return GuardrailContext(
        "predict", metadata={"estimated_cost": estimate, "currency": currency}
    )


def test_advisory_and_exact_settlement():
    guard = CostGuardrail(budget="0.30")
    assert guard.evaluate(context("0.30"))
    assert guard.evaluate(context("0.30"))
    assert not guard.evaluate(context("0.10", "EUR"))
    assert not guard.evaluate(GuardrailContext("predict"))
    first = guard.reserve("0.10")
    assert not guard.evaluate(context("0.21"))
    second = guard.reserve("0.20")
    with pytest.raises(ValueError):
        guard.reserve("0.01")
    guard.commit(first, "0.08")
    guard.release(second)
    assert guard.remaining_budget() == Decimal("0.22")
    with pytest.raises(ValueError):
        guard.commit(first, "0.10")
    with pytest.raises(ValueError):
        guard.release(second)


def test_overrun_and_restore():
    guard = CostGuardrail(budget=10)
    guard.commit(guard.reserve(3), 2)
    hold = guard.reserve(4)
    restored = CostGuardrail.model_validate_json(guard.model_dump_json())
    assert restored.remaining_budget() == 4
    restored.commit(hold, 9)
    assert restored.ledger.spent == 11
    assert restored.remaining_budget() == 0
    assert not restored.evaluate(context(1))


@pytest.mark.parametrize(
    "bad", [-1, "NaN", "Infinity", "invalid", 0.1, True, "0.0000000001"]
)
def test_invalid_amounts_preserve_holds(bad):
    with pytest.raises(ValueError):
        CostGuardrail(budget=bad)
    guard = CostGuardrail(budget=5)
    assert not guard.evaluate(context(bad))
    with pytest.raises(ValueError):
        guard.reserve(bad)
    token = guard.reserve(2)
    with pytest.raises(ValueError):
        guard.commit(token, bad)
    assert guard.remaining_budget() == 3


@pytest.mark.parametrize("bad", [0, -1, True, float("inf"), float("nan")])
def test_invalid_intervals(bad):
    with pytest.raises(ValueError):
        CostGuardrail(budget=1, reset_interval=bad)


def test_window_boundaries(monkeypatch):
    guard = CostGuardrail(budget=5, reset_interval=10)
    start = guard.ledger.start
    guard.commit(guard.reserve(2), 2)
    hold = guard.reserve(3)
    assert guard.remaining_budget() == 0
    monkeypatch.setattr(time, "time", lambda: start + 10)
    assert guard.remaining_budget() == 2
    guard.commit(hold, 4)
    assert guard.remaining_budget() == 1
    monkeypatch.setattr(time, "time", lambda: start + 30)
    assert guard.remaining_budget() == 5


def test_competing_reservations():
    guard = CostGuardrail(budget=5)

    def attempt(_):
        try:
            return guard.reserve(1)
        except ValueError:
            return None

    with ThreadPoolExecutor(max_workers=10) as pool:
        tokens = list(filter(None, pool.map(attempt, range(40))))
    assert len(set(tokens)) == 5
    assert guard.remaining_budget() == 0
