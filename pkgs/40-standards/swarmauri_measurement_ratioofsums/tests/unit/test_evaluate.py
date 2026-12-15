import pytest
from swarmauri_measurement_ratioofsums.RatioOfSumsMeasurement import (
    RatioOfSumsMeasurement,
)


@pytest.mark.unit
def test_evaluation():
    op = RatioOfSumsMeasurement()
    assert op.evaluate([1, 2], [3, 3]) == 0.5
