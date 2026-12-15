import pytest
from swarmauri_measurement_zero.ZeroMeasurement import ZeroMeasurement


@pytest.mark.unit
def test_evaluation():
    op = ZeroMeasurement()
    assert op.evaluate() == op() == 0
