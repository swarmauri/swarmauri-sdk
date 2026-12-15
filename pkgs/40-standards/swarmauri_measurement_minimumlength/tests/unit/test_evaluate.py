import pytest
from swarmauri_measurement_minimumlength.MinimumLengthMeasurement import (
    MinimumLengthMeasurement,
)


@pytest.mark.unit
def test_evaluation():
    op = MinimumLengthMeasurement()
    assert op.evaluate(["abc", "d"]) == 1
