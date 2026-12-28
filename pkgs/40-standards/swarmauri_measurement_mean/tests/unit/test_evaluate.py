import pytest
from swarmauri_measurement_mean.MeanMeasurement import MeanMeasurement


@pytest.mark.unit
def test_evaluation():
    op = MeanMeasurement(unit="score")
    assert op.evaluate([1, 3]) == 2
    assert op.evaluate([]) is None
