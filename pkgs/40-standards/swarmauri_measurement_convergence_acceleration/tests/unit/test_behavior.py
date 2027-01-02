import pytest
from swarmauri_measurement_convergence_acceleration import (
    ConvergenceAccelerationMeasurement,
)


@pytest.mark.unit
def test_behavior():
    p = ConvergenceAccelerationMeasurement()
    assert p.evaluate(-3, -1, 2) == 1
    assert p.calculate(1, -1, 4) == -0.5
    with pytest.raises(ValueError):
        p.evaluate(1, 1, -1)
    assert p.value == -0.5
