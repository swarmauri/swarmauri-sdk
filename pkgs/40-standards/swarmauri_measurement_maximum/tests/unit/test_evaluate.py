import pytest
from swarmauri_measurement_maximum.MaximumMeasurement import MaximumMeasurement


@pytest.mark.unit
def test_evaluation():
    op = MaximumMeasurement()
    assert op.evaluate([2, 3]) == 3
