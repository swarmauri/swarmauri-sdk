import pytest
from swarmauri_measurement_maximumlength.MaximumLengthMeasurement import (
    MaximumLengthMeasurement,
)


@pytest.mark.unit
def test_evaluation():
    op = MaximumLengthMeasurement()
    assert op.evaluate(["abc", "d"]) == 3
