from itertools import product
import pytest
from swarmauri_core.optimizers.IMultiObjectiveOptimizer import (
    IMultiObjectiveOptimizer,
)
from swarmauri_optimizer_pareto import ParetoOptimizer


@pytest.mark.unit
def test_all_small_frontiers():
    optimizer = ParetoOptimizer()
    assert isinstance(optimizer, IMultiObjectiveOptimizer)
    vectors = list(product(range(3), repeat=2))
    for rows in product(vectors, repeat=3):
        candidates = dict(zip("abc", rows, strict=True))
        expected = tuple(
            name
            for name, (x, y) in candidates.items()
            if not any(
                (a > x and b >= y) or (a >= x and b > y) for a, b in rows
            )
        )
        assert optimizer.optimize(candidates) == expected
    assert optimizer.optimize({}) == ()
    with pytest.raises(ValueError):
        optimizer.optimize({"x": [float("nan")]})
