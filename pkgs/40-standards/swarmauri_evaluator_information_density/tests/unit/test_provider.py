import pytest
from swarmauri_evaluator_information_density import InformationDensityEvaluator


@pytest.mark.unit
def test_policy_threshold():
    evaluator = InformationDensityEvaluator()
    assert evaluator.evaluate((1, 2), minimum=0.5) == (0.5, True)
    assert evaluator.evaluate((1, 2), minimum=0.6) == (0.5, False)
    with pytest.raises(ValueError):
        evaluator.evaluate((1, 2), minimum=float("nan"))
