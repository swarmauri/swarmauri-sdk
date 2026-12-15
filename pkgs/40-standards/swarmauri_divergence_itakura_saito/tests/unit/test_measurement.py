import pytest
from swarmauri_divergence_itakura_saito import ItakuraSaitoDivergence


@pytest.mark.unit
def test_measurement():
    measurement = ItakuraSaitoDivergence()
    x, y = [2], [1]
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(0.3068528194400547)
    assert measurement.distances([x], [x, y])[0] == pytest.approx(
        [0, 0.3068528194400547]
    )
    assert measurement.distance(y, x) == pytest.approx(0.1931471805599453)
    assert measurement.reverse_divergence(x, y) == measurement.divergence(y, x)
    assert measurement.symmetric_divergence(
        x, y
    ) == measurement.symmetric_divergence(y, x)
    with pytest.raises(ValueError):
        measurement.distance([0], [1])


@pytest.mark.unit
def test_numeric_boundary():
    assert ItakuraSaitoDivergence().distance([1 + 1e-9], [1]) == pytest.approx(
        5e-19, abs=1e-24
    )
