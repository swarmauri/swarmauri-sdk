"""Convert keyed scores at the boundary of the typed population API."""

from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored
from swarmauri_base.fitness.selection import Selection
from .ParetoImprovementSelector import ParetoImprovementSelector


def select_improvement(subject, *, incumbent, eligible=None):
    """Select a strict improvement in caller priority order."""
    if incumbent not in subject or (
        eligible is not None and not eligible.get(incumbent)
    ):
        raise ValueError("Need a feasible incumbent")
    if eligible is not None and set(eligible) != set(subject):
        raise ValueError("Eligibility mismatch")
    keys = list(subject)
    objectives = tuple(
        Objective(str(i), "score") for i in range(len(subject[incumbent]))
    )
    rows = tuple(
        Scored(
            f"{i:012}",
            Fitness(
                objectives,
                tuple(subject[k]),
                True if eligible is None else eligible[k],
            ),
        )
        for i, k in enumerate(keys)
    )
    result = ParetoImprovementSelector().select(
        Selection(rows, incumbent=f"{keys.index(incumbent):012}")
    )
    return keys[int(result.ids[0])]
