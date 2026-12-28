import pytest
from swarmauri_divergence_pearson_chi_squared import (
    PearsonChiSquaredDivergence,
)


@pytest.mark.unit
def test_measurement():
    measurement = PearsonChiSquaredDivergence()
    x, y = [0.9, 0.1], [0.5, 0.5]
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(0.64)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx(
        [0, 0.64]
    )
    assert measurement.evaluate_many([x, y], [x])[1][
        0
    ] == measurement.evaluate(y, x)
    assert not hasattr(measurement, "divergence")
    with pytest.raises(ValueError):
        measurement.evaluate([0.5], [1])
    assert measurement.evaluate([1, 0], [0, 1]) == float("inf")
    assert measurement.evaluate(y, x) == pytest.approx(16 / 9)


@pytest.mark.unit
def test_numeric_boundary():
    assert PearsonChiSquaredDivergence().evaluate(
        [1, 0], [1e-200, 1]
    ) == pytest.approx(1e200)
