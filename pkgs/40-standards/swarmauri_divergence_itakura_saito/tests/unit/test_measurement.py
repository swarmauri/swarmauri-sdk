import pytest
from swarmauri_divergence_itakura_saito import ItakuraSaitoDivergence


@pytest.mark.unit
def test_measurement():
    measurement = ItakuraSaitoDivergence()
    x, y = [2], [1]
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(0.3068528194400547)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx(
        [0, 0.3068528194400547]
    )
    assert measurement.evaluate(y, x) == pytest.approx(0.1931471805599453)
    assert measurement.evaluate_many([x, y], [x])[1][
        0
    ] == measurement.evaluate(y, x)
    assert not hasattr(measurement, "divergence")
    with pytest.raises(ValueError):
        measurement.evaluate([0], [1])


@pytest.mark.unit
def test_numeric_boundary():
    assert ItakuraSaitoDivergence().evaluate([1 + 1e-9], [1]) == pytest.approx(
        5e-19, abs=1e-24
    )
