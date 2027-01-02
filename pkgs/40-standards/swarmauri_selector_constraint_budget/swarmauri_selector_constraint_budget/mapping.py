"""Convert keyed scores at the boundary of the typed population API."""

from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored
from swarmauri_base.fitness.selection import Selection
from .ConstraintBudgetSelector import ConstraintBudgetSelector
from math import isfinite


def select_budget(subject, *, costs, budget, floors):
    """Choose the least costly feasible nondominated policy."""
    if (
        not isinstance(subject, dict)
        or not subject
        or not isinstance(costs, dict)
        or set(costs) != set(subject)
    ):
        raise ValueError("Expected aligned costs and scores")
    if any(
        type(x) not in (int, float) or not isfinite(x) or x < 0
        for x in (budget, *costs.values())
    ):
        raise ValueError("Expected finite nonnegative costs")
    bounds = tuple(floors)
    rows = {k: tuple(v) for k, v in subject.items()}
    if not bounds or any(
        len(v) != len(bounds)
        or any(type(x) not in (int, float) or not isfinite(x) for x in v)
        for v in [bounds, *rows.values()]
    ):
        raise ValueError("Expected aligned finite objectives")
    objectives = tuple(
        Objective(str(i), "score", limit=v) for i, v in enumerate(bounds)
    )
    keys = list(rows)
    scored = tuple(
        Scored(f"{i:012}", Fitness(objectives, rows[key]), costs[key])
        for i, key in enumerate(keys)
    )
    result = ConstraintBudgetSelector().select(
        Selection(scored, budget=budget)
    )
    return keys[int(result.ids[0])] if result.ids else None
