import pytest
from swarmauri_optimizer_constraint_budget import ConstraintBudgetOptimizer

pytestmark = pytest.mark.unit


def test_budget():
    m = ConstraintBudgetOptimizer()
    args = dict(
        subject={
            "bad": (1, 0),
            "short": (1, 1),
            "long": (2, 2),
            "tie": (1, 2),
        },
        costs={"bad": 1, "short": 3, "long": 4, "tie": 3},
        floors=(1, 1),
    )
    assert m.evaluate(**args, budget=4) == "tie"
    assert m.evaluate(**args, budget=2) is None


@pytest.mark.parametrize("cost", [-1, float("inf"), True])
def test_invalid(cost):
    with pytest.raises(ValueError):
        ConstraintBudgetOptimizer().evaluate(
            {"a": (1,)}, costs={"a": cost}, budget=2, floors=(0,)
        )
