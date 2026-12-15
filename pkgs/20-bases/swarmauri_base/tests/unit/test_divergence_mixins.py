import pytest
from swarmauri_base.divergences import DivergenceBase, BregmanDivergenceMixin
from swarmauri_core.divergences import IBregmanDivergence


class Quadratic(BregmanDivergenceMixin, DivergenceBase):
    def potential(self, x):
        return sum(v * v for v in x)

    def gradient(self, x):
        return [2 * v for v in x]


@pytest.mark.unit
def test_quadratic_bregman():
    op = Quadratic()
    assert isinstance(op, IBregmanDivergence)
    assert op.divergences([[0], [2]], [[1], [3]]) == [[1, 9], [1, 1]]
    assert op.divergence([2], [3]) == 1
    with pytest.raises(ValueError):
        op.distance([float("nan")], [1])
