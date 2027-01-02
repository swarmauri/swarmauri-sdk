import pytest
from swarmauri_measurement_unnecessary_function_word_ratio import (
    UnnecessaryFunctionWordRatioMeasurement,
)


@pytest.mark.unit
def test_boundaries():
    ev = UnnecessaryFunctionWordRatioMeasurement()
    assert ev.evaluate([], 4) == 0
    for bad in [[-1], [3], [0, 0], [True]]:
        with pytest.raises(ValueError):
            ev.evaluate(bad, 3)
