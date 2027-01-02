import pytest
from swarmauri_measurement_convergence_velocity import (
    ConvergenceVelocityMeasurement,
)


@pytest.mark.unit
def test_behavior():
    p = ConvergenceVelocityMeasurement()
    assert p.evaluate(2, 5, 2) == -1.5
    assert p.calculate(3, 1, 4) == 0.5
    with pytest.raises(ValueError):
        p.evaluate(2, 1, 0)
    assert p.value == 0.5
