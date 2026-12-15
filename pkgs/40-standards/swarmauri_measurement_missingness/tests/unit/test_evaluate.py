import pytest
from swarmauri_measurement_missingness.MissingnessMeasurement import (
    MissingnessMeasurement,
)


@pytest.mark.unit
def test_evaluation():
    op = MissingnessMeasurement()
    assert op.evaluate([1, None]) == op([1, None])
