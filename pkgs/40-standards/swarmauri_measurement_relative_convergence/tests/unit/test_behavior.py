import pytest
from swarmauri_measurement_relative_convergence import (
    RelativeConvergenceMeasurement,
)


@pytest.mark.unit
def test_behavior():
    p = RelativeConvergenceMeasurement()
    assert p.evaluate(4, 6) == -0.5
    assert p.calculate(0, 1) is None
    with pytest.raises(ValueError):
        p.evaluate(-1, 2)
    assert p.value is None
