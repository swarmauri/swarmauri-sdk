import pytest
from swarmauri_quasimetric_asymmetric_hamming import (
    AsymmetricHammingQuasimetric,
)


@pytest.mark.unit
def test_measurement():
    measurement = AsymmetricHammingQuasimetric(set_cost=5, clear_cost=1)
    x, y = [0, 1, 0], [1, 0, 1]
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(11)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx([0, 11])
    assert measurement.evaluate(y, x) == pytest.approx(7)
    with pytest.raises(ValueError):
        AsymmetricHammingQuasimetric(set_cost=0, clear_cost=1)
