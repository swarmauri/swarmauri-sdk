import pytest
from swarmauri_divergence_kl import KLDivergence


@pytest.mark.unit
def test_measurement():
    measurement = KLDivergence()
    x, y = [0.9, 0.1], [0.5, 0.5]
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(0.3680642071684971)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx(
        [0, 0.3680642071684971]
    )
    assert measurement.evaluate_many([x, y], [x])[1][
        0
    ] == measurement.evaluate(y, x)
    assert not hasattr(measurement, "divergence")
    with pytest.raises(ValueError):
        measurement.evaluate([0.5], [1])
    assert measurement.evaluate([1, 0], [0, 1]) == float("inf")
    assert measurement.evaluate(y, x) == pytest.approx(0.5108256237659907)
