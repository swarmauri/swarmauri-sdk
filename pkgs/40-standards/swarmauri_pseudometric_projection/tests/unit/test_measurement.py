import pytest
from swarmauri_pseudometric_projection import ProjectionPseudometric


@pytest.mark.unit
def test_measurement():
    measurement = ProjectionPseudometric(matrix=[[1, 0]])
    x, y = [1, 2], [4, 9]
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(3)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx([0, 3])
    assert measurement.check_symmetry(x, y)
    assert measurement.check_weak_identity(x, y)
    assert measurement.evaluate(x, [1, 99]) == 0
    with pytest.raises(ValueError):
        ProjectionPseudometric(matrix=[])


@pytest.mark.unit
def test_mixed_coordinate_precision():
    metric = ProjectionPseudometric(matrix=[[1]])
    x, y = [2**53 + 1], [float(2**53)]
    assert metric.evaluate(x, y) == 1
    assert metric.evaluate(y, x) == 1
    assert metric.evaluate_many([x, y], [x, y]) == [[0, 1], [1, 0]]
