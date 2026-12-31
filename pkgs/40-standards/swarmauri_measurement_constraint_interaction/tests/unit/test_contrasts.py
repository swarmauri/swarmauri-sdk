import pytest
from swarmauri_measurement_constraint_interaction import (
    ConstraintInteractionMeasurement,
)

pytestmark = pytest.mark.unit


def test_mixed_difference():
    m = ConstraintInteractionMeasurement()
    cells = {
        frozenset(k for j, k in enumerate("abc") if mask & (1 << j)): 1.0
        for mask in range(8)
    }
    assert m.evaluate(cells, factors=("a", "b")) == 0
    cells[frozenset("abc")] = 0
    assert m.evaluate(cells, factors=("a", "b", "c")) == -1
    assert m.evaluate(cells, factors=("a", "b")) == -0.5
    cells.pop(frozenset())
    with pytest.raises(ValueError):
        m.evaluate(cells, factors=("a", "b"))


@pytest.mark.parametrize("factors", [[], "ab", ["d", "b"], ["a"]])
def test_missing(factors):
    with pytest.raises(ValueError):
        ConstraintInteractionMeasurement().evaluate(
            {frozenset(): 0}, factors=factors
        )
