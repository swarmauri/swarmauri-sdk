import pytest
from swarmauri_divergence_renyi import RenyiDivergence


@pytest.mark.unit
def test_measurement():
    measurement = RenyiDivergence(alpha=2)
    x, y = [0.9, 0.1], [0.5, 0.5]
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(0.494696241836107)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx(
        [0, 0.494696241836107]
    )
    assert measurement.evaluate_many([x, y], [x])[1][
        0
    ] == measurement.evaluate(y, x)
    assert not hasattr(measurement, "divergence")
    with pytest.raises(ValueError):
        measurement.evaluate([0.5], [1])
    assert RenyiDivergence(alpha=1).evaluate(x, y) == pytest.approx(
        0.3680642071684971
    )
    assert RenyiDivergence(alpha=0.5).evaluate([1, 0], [0, 1]) == float("inf")


@pytest.mark.unit
def test_numeric_boundary():
    assert RenyiDivergence(alpha=1e308).evaluate(
        [1, 0], [0.01, 0.99]
    ) == pytest.approx(4.605170186)
