import pytest
from swarmauri_semimetric_bray_curtis import BrayCurtisSemimetric


@pytest.mark.unit
def test_measurement():
    measurement = BrayCurtisSemimetric()
    x, y = [1, 2], [2, 1]
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(0.3333333333333333)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx(
        [0, 0.3333333333333333]
    )
    assert measurement.check_symmetry(x, y)
    assert measurement.evaluate([0], [0]) == 0
    with pytest.raises(ValueError):
        measurement.evaluate([-1], [2])


@pytest.mark.unit
def test_numeric_boundary():
    assert BrayCurtisSemimetric().evaluate([1e308, 0], [0, 1e308]) == 1
