import pytest
from swarmauri_divergence_kl import KLDivergence


@pytest.mark.unit
def test_measurement():
    measurement = KLDivergence()
    x, y = [0.9, 0.1], [0.5, 0.5]
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(0.3680642071684971)
    assert measurement.distances([x], [x, y])[0] == pytest.approx(
        [0, 0.3680642071684971]
    )
    assert measurement.reverse_divergence(x, y) == measurement.divergence(y, x)
    assert measurement.symmetric_divergence(
        x, y
    ) == measurement.symmetric_divergence(y, x)
    with pytest.raises(ValueError):
        measurement.distance([0.5], [1])
    assert measurement.distance([1, 0], [0, 1]) == float("inf")
    assert measurement.distance(y, x) == pytest.approx(0.5108256237659907)
