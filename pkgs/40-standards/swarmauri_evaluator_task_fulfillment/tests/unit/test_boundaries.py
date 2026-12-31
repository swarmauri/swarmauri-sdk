import pytest
from swarmauri_evaluator_task_fulfillment import TaskFulfillmentEvaluator


@pytest.mark.unit
def test_boundaries():
    ev = TaskFulfillmentEvaluator()
    assert not ev.evaluate({"edited": False}, required=["edited"])
    with pytest.raises(ValueError):
        ev.evaluate({"edited": True}, required=["edited", "correct"])
