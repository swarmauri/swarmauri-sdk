import pytest
from swarmauri_divergence_pearson_chi_squared import (
    PearsonChiSquaredDivergence,
)


@pytest.mark.unit
def test_measurement():
    measurement = PearsonChiSquaredDivergence()
    x, y = [0.9, 0.1], [0.5, 0.5]
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(0.64)
    assert measurement.distances([x], [x, y])[0] == pytest.approx([0, 0.64])
    assert measurement.reverse_divergence(x, y) == measurement.divergence(y, x)
    assert measurement.symmetric_divergence(
        x, y
    ) == measurement.symmetric_divergence(y, x)
    with pytest.raises(ValueError):
        measurement.distance([0.5], [1])
    assert measurement.distance([1, 0], [0, 1]) == float("inf")
    assert measurement.distance(y, x) == pytest.approx(16 / 9)


@pytest.mark.unit
def test_numeric_boundary():
    assert PearsonChiSquaredDivergence().distance(
        [1, 0], [1e-200, 1]
    ) == pytest.approx(1e200)
