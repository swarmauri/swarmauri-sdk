import pytest
from swarmauri_measurement_completeness.CompletenessMeasurement import (
    CompletenessMeasurement,
)


@pytest.mark.unit
def test_evaluation():
    op = CompletenessMeasurement()
    assert op.evaluate([1, None]) == op([1, None])
