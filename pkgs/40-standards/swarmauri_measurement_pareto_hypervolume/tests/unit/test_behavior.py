import pytest
from swarmauri_measurement_pareto_hypervolume import (
    ParetoHypervolumeMeasurement,
)


@pytest.mark.unit
def test_behavior():
    p = ParetoHypervolumeMeasurement()
    assert p.evaluate([(2, 2), (2, 2), (1, 2)], reference=(1, 1)) == 1
    assert (
        p.evaluate([(2, 1, 1), (1, 2, 1), (1, 1, 2)], reference=(0, 0, 0)) == 4
    )
    assert p.evaluate([], reference=[0]) == 0
    with pytest.raises(ValueError):
        p.evaluate([(1, -1)], reference=(0, 0))
    with pytest.raises(ValueError):
        p.evaluate([(2,)], reference=(0, 0))
