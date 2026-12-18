from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.optimizers.OptimizerBase import OptimizerBase
from math import isfinite


@ComponentBase.register_type(OptimizerBase, "WeightedSetCoverOptimizer")
class WeightedSetCoverOptimizer(OptimizerBase):
    """Greedily select low cost references per newly covered
    requirement."""

    type: Literal["WeightedSetCoverOptimizer"] = "WeightedSetCoverOptimizer"

    def optimize(self, candidates, *, universe, costs=None):
        remaining = set(universe)
        costs = {} if costs is None else costs
        if costs.keys() - candidates.keys() or any(
            not isfinite(v) or v <= 0 for v in costs.values()
        ):
            raise ValueError("Expected positive costs for known references")
        sets = {k: set(v) for k, v in candidates.items()}
        selected = []
        while remaining:
            options = [
                (costs.get(k, 1) / len(hits), k, hits)
                for k, s in sets.items()
                if (hits := s & remaining)
            ]
            if not options:
                break
            _, key, hits = min(options)
            selected.append((key, frozenset(hits)))
            remaining -= hits
        return dict(
            method="greedy", selected=selected, unresolved=frozenset(remaining)
        )
