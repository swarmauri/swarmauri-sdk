import pytest
from swarmauri_semimetric_squared_hellinger import SquaredHellingerSemimetric


@pytest.mark.unit
def test_measurement():
    measurement = SquaredHellingerSemimetric()
    x, y = [0.9, 0.1], [0.5, 0.5]
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(0.1055728090000841)
    assert measurement.distances([x], [x, y])[0] == pytest.approx(
        [0, 0.1055728090000841]
    )
    assert measurement.check_symmetry(x, y)
    with pytest.raises(ValueError):
        measurement.distance([0.5], [1])
    assert measurement.distance([1, 0], [0, 1]) == pytest.approx(1)
