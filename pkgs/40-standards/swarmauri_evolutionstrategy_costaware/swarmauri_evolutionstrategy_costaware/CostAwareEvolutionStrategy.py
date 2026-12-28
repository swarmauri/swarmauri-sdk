from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evolution_strategies.EvolutionStrategyBase import (
    EvolutionStrategyBase,
)
from itertools import islice
from math import isfinite
from swarmauri_evolutionstrategy_deterministicfirst import (
    DeterministicFirstEvolutionStrategy,
)


@ComponentBase.register_type(
    EvolutionStrategyBase, "CostAwareEvolutionStrategy"
)
class CostAwareEvolutionStrategy(EvolutionStrategyBase):
    """Estimate a search prefix from warm inference time and cost
    per verification."""

    type: Literal["CostAwareEvolutionStrategy"] = "CostAwareEvolutionStrategy"

    def evolve(
        self,
        parent,
        baseline,
        evaluate,
        *,
        candidates,
        limit,
        check_seconds,
        wave_seconds,
        propose=None,
        neighbors=None,
    ):
        if not all(
            isfinite(t) and t > 0 for t in (wave_seconds, check_seconds)
        ):
            raise ValueError("Invalid timings")
        budget = min(limit, int(wave_seconds / check_seconds))
        result = DeterministicFirstEvolutionStrategy().evolve(
            parent,
            baseline,
            evaluate,
            candidates=islice(candidates, budget),
            limit=limit,
            propose=propose,
            neighbors=neighbors,
        )
        return dict(result, estimated_prefix=budget)
