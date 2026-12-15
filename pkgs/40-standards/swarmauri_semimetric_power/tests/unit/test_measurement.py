import pytest
from swarmauri_semimetric_power import PowerSemimetric


@pytest.mark.unit
def test_measurement():
    measurement = PowerSemimetric(metric=lambda a, b: abs(a - b), power=2)
    x, y = 0, 2
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(4)
    assert measurement.distances([x], [x, y])[0] == pytest.approx([0, 4])
    assert measurement.check_symmetry(x, y)
    assert measurement.distance(x, y) > measurement.distance(
        x, 1
    ) + measurement.distance(1, y)
