from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.search_strategies.SearchStrategyBase import (
    SearchStrategyBase,
)


@ComponentBase.register_type(SearchStrategyBase, "NeighborhoodSearchStrategy")
class NeighborhoodSearchStrategy(SearchStrategyBase):
    """Order finite edits by minimum Hamming distance to aligned
    seeds."""

    type: Literal["NeighborhoodSearchStrategy"] = "NeighborhoodSearchStrategy"

    def propose(self, context, *, seeds):
        seeds = [tuple(x) for x in seeds]
        if not seeds:
            raise ValueError("Expected seeds")

        def distance(x):
            return min(
                sum(a != b for a, b in zip(x, s, strict=True)) for s in seeds
            )

        return iter(sorted(context, key=distance))
