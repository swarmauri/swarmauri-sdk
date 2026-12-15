import pytest
from swarmauri_pseudometric_pullback import PullbackPseudometric


@pytest.mark.unit
def test_measurement():
    measurement = PullbackPseudometric(
        transform=lambda x: x[:2],
        metric=lambda a, b: sum(abs(i - j) for i, j in zip(a, b, strict=True)),
    )
    x, y = [1, 2, 3], [1, 2, 9]
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(0)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx([0, 0])
    assert measurement.check_symmetry(x, y)
    assert measurement.check_weak_identity(x, y)
    assert measurement.evaluate(x, [2, 3, 4]) == 2
