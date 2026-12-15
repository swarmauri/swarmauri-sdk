import pytest
from swarmauri_divergence_bregman import BregmanDivergence


@pytest.mark.unit
def test_measurement():
    measurement = BregmanDivergence(
        potential_fn=lambda x: sum(v * v for v in x),
        gradient_fn=lambda x: [2 * v for v in x],
    )
    x, y = [1, 2], [3, 4]
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(8)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx([0, 8])
    assert measurement.evaluate_many([x, y], [x])[1][
        0
    ] == measurement.evaluate(y, x)
    assert not hasattr(measurement, "divergence")
    with pytest.raises(ValueError):
        measurement.evaluate(x, [1])
