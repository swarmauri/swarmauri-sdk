import pytest
from swarmauri_measurement_tokencountestimator import (
    TokenCountEstimatorMeasurement,
)


@pytest.mark.unit
def test_evaluation():
    op = TokenCountEstimatorMeasurement()
    assert op.evaluate("") == op.calculate("")
