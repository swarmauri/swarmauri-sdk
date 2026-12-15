import pytest
from swarmauri_semimetric_jensen_shannon import JensenShannonSemimetric


@pytest.mark.unit
def test_measurement():
    measurement = JensenShannonSemimetric()
    x, y = [0.9, 0.1], [0.5, 0.5]
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(0.1017492250791967)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx(
        [0, 0.1017492250791967]
    )
    assert measurement.check_symmetry(x, y)
    with pytest.raises(ValueError):
        measurement.evaluate([0.5], [1])
    assert measurement.evaluate([1, 0], [0, 1]) == pytest.approx(0.69314718056)


@pytest.mark.unit
def test_numeric_boundary():
    assert JensenShannonSemimetric().evaluate([1, 5e-324], [1, 0]) >= 0
