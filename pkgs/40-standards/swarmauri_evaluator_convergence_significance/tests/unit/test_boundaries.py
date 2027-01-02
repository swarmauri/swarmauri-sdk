import pytest
from swarmauri_evaluator_convergence_significance import (
    ConvergenceSignificanceEvaluator,
)


@pytest.mark.unit
def test_boundaries():
    ev = ConvergenceSignificanceEvaluator()
    assert not ev.evaluate([4, 3, 2, 1])
    assert ev.evaluate([5, 4, 3, 2, 1])
    assert not ev.evaluate([5, 4, 3, 2, 1], tests=4)
    assert not ev.evaluate([1, 2, 3, 4, 5, 6])
    with pytest.raises(ValueError):
        ev.evaluate([1, 2], tests=0)
