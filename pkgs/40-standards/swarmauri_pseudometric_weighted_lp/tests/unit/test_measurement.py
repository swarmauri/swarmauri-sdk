import pytest
from swarmauri_pseudometric_weighted_lp import WeightedLpPseudometric


@pytest.mark.unit
def test_measurement():
    measurement = WeightedLpPseudometric(weights=[1, 4, 0])
    x, y = [0, 0, 0], [3, 2, 9]
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(5)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx([0, 5])
    assert measurement.check_symmetry(x, y)
    assert measurement.check_weak_identity(x, y)
    assert measurement.evaluate(x, [0, 0, 99]) == 0
    with pytest.raises(ValueError):
        WeightedLpPseudometric(weights=[-1])


@pytest.mark.unit
def test_numeric_boundary():
    assert WeightedLpPseudometric(weights=[1]).evaluate([1e200], [0]) == 1e200


@pytest.mark.unit
def test_large_weights_keep_representable_distance():
    metric = WeightedLpPseudometric(weights=[1e308, 1e308], p=2)
    assert metric.evaluate([0, 0], [1, 1]) == pytest.approx(2**0.5 * 1e154)


@pytest.mark.unit
def test_disparate_weights_and_deltas():
    metric = WeightedLpPseudometric(weights=[1e308, 1e-308], p=2)
    assert metric.evaluate([0, 0], [1e-154, 1e154]) == pytest.approx(2**0.5)
