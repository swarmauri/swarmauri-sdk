import pytest
from swarmauri_evaluator_negation import NegationEvaluator


@pytest.mark.unit
def test_conflict():
    p = NegationEvaluator()
    assert (
        p.evaluate(
            "Meals excluded. Parking included.",
            excluded="parking",
            included="meals",
        )
        == "contradicted"
    )
