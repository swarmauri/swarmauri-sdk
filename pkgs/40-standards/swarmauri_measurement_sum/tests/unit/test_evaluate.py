import pytest
from swarmauri_measurement_sum.SumMeasurement import SumMeasurement


@pytest.mark.unit
def test_evaluation():
    op = SumMeasurement()
    assert op.evaluate([2, 3]) == 5
