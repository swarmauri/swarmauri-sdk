import pytest
from swarmauri_quasimetric_asymmetric_l1 import AsymmetricL1Quasimetric


@pytest.mark.unit
def test_measurement():
    measurement = AsymmetricL1Quasimetric(increase_cost=5, decrease_cost=1)
    x, y = [2], [8]
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(30)
    assert measurement.distances([x], [x, y])[0] == pytest.approx([0, 30])
    assert measurement.distance(y, x) == pytest.approx(6)
    with pytest.raises(ValueError):
        AsymmetricL1Quasimetric(increase_cost=0, decrease_cost=1)
