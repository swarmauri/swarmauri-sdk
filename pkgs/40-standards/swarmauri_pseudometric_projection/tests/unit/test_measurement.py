import pytest
from swarmauri_pseudometric_projection import ProjectionPseudometric


@pytest.mark.unit
def test_measurement():
    measurement = ProjectionPseudometric(matrix=[[1, 0]])
    x, y = [1, 2], [4, 9]
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(3)
    assert measurement.distances([x], [x, y])[0] == pytest.approx([0, 3])
    assert measurement.check_symmetry(x, y)
    assert measurement.check_weak_identity(x, y)
    assert measurement.distance(x, [1, 99]) == 0
    with pytest.raises(ValueError):
        ProjectionPseudometric(matrix=[])
