import pytest
from swarmauri_measurement_modified_mann_kendall import (
    ModifiedMannKendallMeasurement,
)


@pytest.mark.unit
def test_behavior():
    p = ModifiedMannKendallMeasurement()
    assert p.evaluate(range(10), block=2).p_value == pytest.approx(2 / 120)
    assert p.evaluate([1] * 10, block=2).p_value == 1
    assert p.evaluate(range(20), block=2, resamples=100) == p.evaluate(
        range(20), block=2, resamples=100
    )
    assert p.evaluate(range(10, 0, -1), block=2).statistic == -45
    with pytest.raises(ValueError):
        p.evaluate(range(9), block=2)
