import pytest
from swarmauri_divergence_bregman import BregmanDivergence


@pytest.mark.unit
def test_measurement():
    measurement = BregmanDivergence(
        potential_fn=lambda x: sum(v * v for v in x),
        gradient_fn=lambda x: [2 * v for v in x],
    )
    x, y = [1, 2], [3, 4]
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(8)
    assert measurement.distances([x], [x, y])[0] == pytest.approx([0, 8])
    assert measurement.reverse_divergence(x, y) == measurement.divergence(y, x)
    assert measurement.symmetric_divergence(
        x, y
    ) == measurement.symmetric_divergence(y, x)
    with pytest.raises(ValueError):
        measurement.distance(x, [1])
