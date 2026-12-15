import pytest
from swarmauri_pseudometric_weighted_lp import WeightedLpPseudometric


@pytest.mark.unit
def test_measurement():
    measurement = WeightedLpPseudometric(weights=[1, 4, 0])
    x, y = [0, 0, 0], [3, 2, 9]
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(5)
    assert measurement.distances([x], [x, y])[0] == pytest.approx([0, 5])
    assert measurement.check_symmetry(x, y)
    assert measurement.check_weak_identity(x, y)
    assert measurement.distance(x, [0, 0, 99]) == 0
    with pytest.raises(ValueError):
        WeightedLpPseudometric(weights=[-1])


@pytest.mark.unit
def test_numeric_boundary():
    assert WeightedLpPseudometric(weights=[1]).distance([1e200], [0]) == 1e200
