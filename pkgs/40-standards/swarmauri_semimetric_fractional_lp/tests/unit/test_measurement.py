import pytest
from swarmauri_semimetric_fractional_lp import FractionalLpSemimetric


@pytest.mark.unit
def test_measurement():
    measurement = FractionalLpSemimetric(p=0.5)
    x, y = [0, 0], [1, 1]
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(4)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx([0, 4])
    assert measurement.check_symmetry(x, y)
    with pytest.raises(ValueError):
        FractionalLpSemimetric(p=1)
