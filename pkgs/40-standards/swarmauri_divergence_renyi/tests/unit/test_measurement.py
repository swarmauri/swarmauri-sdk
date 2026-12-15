import pytest
from swarmauri_divergence_renyi import RenyiDivergence


@pytest.mark.unit
def test_measurement():
    measurement = RenyiDivergence(alpha=2)
    x, y = [0.9, 0.1], [0.5, 0.5]
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(0.494696241836107)
    assert measurement.distances([x], [x, y])[0] == pytest.approx(
        [0, 0.494696241836107]
    )
    assert measurement.reverse_divergence(x, y) == measurement.divergence(y, x)
    assert measurement.symmetric_divergence(
        x, y
    ) == measurement.symmetric_divergence(y, x)
    with pytest.raises(ValueError):
        measurement.distance([0.5], [1])
    assert RenyiDivergence(alpha=1).distance(x, y) == pytest.approx(
        0.3680642071684971
    )
    assert RenyiDivergence(alpha=0.5).distance([1, 0], [0, 1]) == float("inf")


@pytest.mark.unit
def test_numeric_boundary():
    assert RenyiDivergence(alpha=1e308).distance(
        [1, 0], [0.01, 0.99]
    ) == pytest.approx(4.605170186)
