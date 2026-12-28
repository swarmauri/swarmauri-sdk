import pytest
from swarmauri_base.divergences import DivergenceBase
from swarmauri_semimetric_symmetrized import SymmetrizedSemimetric


class DirectionalCost(DivergenceBase):
    def evaluate(self, x, y):
        return max(2 * (y - x), x - y)


@pytest.mark.unit
def test_directed_composition():
    source = DirectionalCost()
    op = SymmetrizedSemimetric(divergence=source)
    assert op.evaluate_many([1, 4], iter([1, 4])) == [[0, 4.5], [4.5, 0]]
    assert source.evaluate(1, 4) == 6
    with pytest.raises(ValueError):
        SymmetrizedSemimetric(divergence=object())


@pytest.mark.unit
def test_reject_unbounded_direction():
    class MissingSupport(DivergenceBase):
        def evaluate(self, x, y):
            return float("inf") if x > y else y - x

    op = SymmetrizedSemimetric(divergence=MissingSupport())
    with pytest.raises(ValueError, match="finite"):
        op.evaluate(1, 4)
