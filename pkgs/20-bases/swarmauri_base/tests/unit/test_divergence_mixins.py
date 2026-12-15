import pytest
from swarmauri_base.divergences import DivergenceBase, BregmanDivergenceMixin
from swarmauri_core.divergences import IDivergence


class Quadratic(BregmanDivergenceMixin, DivergenceBase):
    def _potential(self, x):
        return sum(v * v for v in x)

    def _gradient(self, x):
        return [2 * v for v in x]


@pytest.mark.unit
def test_quadratic_bregman():
    op = Quadratic()
    assert isinstance(op, IDivergence)
    assert op.evaluate_many([[0], [2]], [[1], [3]]) == [[1, 9], [1, 1]]
    assert op.evaluate([2], [3]) == 1
    with pytest.raises(ValueError):
        op.evaluate([float("nan")], [1])
