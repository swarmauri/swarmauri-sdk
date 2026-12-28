import pytest
from swarmauri_measurement_firstimpression.FirstImpressionMeasurement import (
    FirstImpressionMeasurement,
)


@pytest.mark.unit
def test_evaluation():
    op = FirstImpressionMeasurement(unit="score")
    assert op.evaluate() == op()
