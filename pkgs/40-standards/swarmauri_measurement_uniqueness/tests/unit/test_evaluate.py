import pytest
from swarmauri_measurement_uniqueness.UniquenessMeasurement import (
    UniquenessMeasurement,
)


@pytest.mark.unit
def test_evaluation():
    op = UniquenessMeasurement()
    assert op.evaluate([1, 1]) == op.call([1, 1])
