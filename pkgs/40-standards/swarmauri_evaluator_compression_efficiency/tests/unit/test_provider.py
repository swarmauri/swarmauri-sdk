import pytest
from swarmauri_evaluator_compression_efficiency import (
    CompressionEfficiencyEvaluator,
)


@pytest.mark.unit
def test_policy_threshold():
    evaluator = CompressionEfficiencyEvaluator()
    assert evaluator.evaluate((0.5, 1), minimum=0.5) == (0.5, True)
    assert evaluator.evaluate((0.5, 1), minimum=0.6) == (0.5, False)
    with pytest.raises(ValueError):
        evaluator.evaluate((0.5, 1), minimum=float("nan"))
