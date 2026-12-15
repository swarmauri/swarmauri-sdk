import pytest
from swarmauri_measurement_minimum.MinimumMeasurement import MinimumMeasurement


@pytest.mark.unit
def test_evaluation():
    op = MinimumMeasurement()
    assert op.evaluate([2, 3]) == 2
