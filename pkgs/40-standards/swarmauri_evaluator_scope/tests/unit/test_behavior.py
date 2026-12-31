import pytest
from swarmauri_evaluator_scope import ScopeEvaluator


@pytest.mark.unit
def test_conflict():
    p = ScopeEvaluator()
    assert (
        p.evaluate(
            "One free change per order", item="ticket", benefit="change"
        )
        == "contradicted"
    )
