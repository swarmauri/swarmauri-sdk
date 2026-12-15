import pytest
from swarmauri_pseudometric_kernel import KernelPseudometric


@pytest.mark.unit
def test_measurement():
    measurement = KernelPseudometric(kernel=lambda x, y: x * x * y * y)
    x, y = -2, 2
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(0)
    assert measurement.distances([x], [x, y])[0] == pytest.approx([0, 0])
    assert measurement.check_symmetry(x, y)
    assert measurement.check_weak_identity(x, y)
    assert measurement.distance(x, 3) == 5
