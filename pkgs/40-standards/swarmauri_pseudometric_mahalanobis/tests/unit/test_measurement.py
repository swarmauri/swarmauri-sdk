import pytest
from swarmauri_pseudometric_mahalanobis import MahalanobisPseudometric


@pytest.mark.unit
def test_measurement():
    measurement = MahalanobisPseudometric(matrix=[[1, 0], [0, 0]])
    x, y = [1, 2], [4, 9]
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(3)
    assert measurement.distances([x], [x, y])[0] == pytest.approx([0, 3])
    assert measurement.check_symmetry(x, y)
    assert measurement.check_weak_identity(x, y)
    assert measurement.distance(x, [1, 99]) == 0
    with pytest.raises(ValueError):
        MahalanobisPseudometric(matrix=[[1, 2], [2, 1]])


@pytest.mark.unit
def test_numeric_boundary():
    op = MahalanobisPseudometric(matrix=[[1] * 3] * 3)
    assert op.distance([1, 0, 0], [0, 1, 0]) == 0


@pytest.mark.unit
def test_mixed_coordinate_precision():
    metric = MahalanobisPseudometric(matrix=[[1]])
    x, y = [2**53 + 1], [float(2**53)]
    assert metric.distance(x, y) == 1
    assert metric.distance(y, x) == 1
