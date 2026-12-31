import pytest
from swarmauri_evaluator_quantity import QuantityEvaluator


@pytest.mark.unit
def test_conflict():
    p = QuantityEvaluator()
    assert (
        p.evaluate("At least 31 cases", value=31, unit="cases")
        == "contradicted"
    )
