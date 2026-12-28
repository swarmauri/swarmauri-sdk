import pytest
from swarmauri_measurement_distinctiveness.DistinctivenessMeasurement import (
    DistinctivenessMeasurement,
)


@pytest.mark.unit
def test_evaluation():
    op = DistinctivenessMeasurement()
    assert op.evaluate([1, 1]) == op.call([1, 1])
