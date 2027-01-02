import pytest
from swarmauri_measurement_recoverable_copula_ratio import (
    RecoverableCopulaRatioMeasurement,
)


@pytest.mark.unit
def test_boundaries():
    ev = RecoverableCopulaRatioMeasurement()
    assert ev.evaluate([], 4) == 0
    for bad in [[-1], [3], [0, 0], [True]]:
        with pytest.raises(ValueError):
            ev.evaluate(bad, 3)
