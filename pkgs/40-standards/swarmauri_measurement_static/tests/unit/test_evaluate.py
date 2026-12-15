import pytest
from swarmauri_measurement_static.StaticMeasurement import StaticMeasurement


@pytest.mark.unit
def test_evaluation():
    op = StaticMeasurement(unit="score")
    assert op.evaluate() == op()
