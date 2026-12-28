import pytest
from swarmauri_base.divergences import DivergenceBase
from swarmauri_divergence_reverse import ReverseDivergence


class DirectionalCost(DivergenceBase):
    def evaluate(self, x, y):
        return max(2 * (y - x), x - y)


@pytest.mark.unit
def test_directed_composition():
    source = DirectionalCost()
    op = ReverseDivergence(divergence=source)
    assert op.evaluate_many([1, 4], iter([1, 4])) == [[0, 3], [6, 0]]
    assert source.evaluate(1, 4) == 6
    with pytest.raises(ValueError):
        ReverseDivergence(divergence=object())
    assert ReverseDivergence(divergence=op).evaluate(1, 4) == 6
