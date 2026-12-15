import pytest
from swarmauri_measurement_patternmatching.PatternMatchingMeasurement import (
    PatternMatchingMeasurement,
)


@pytest.mark.unit
def test_evaluation():
    op = PatternMatchingMeasurement()
    import pandas as pd

    frame = pd.DataFrame({"x": ["ab", "bc"]})
    assert (
        op.evaluate(frame, column="x", pattern="^a")
        == op.calculate(frame, "x", "^a")
        == 50
    )
