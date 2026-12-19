from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.optimizers.OptimizerBase import OptimizerBase
from math import fsum, isfinite


@ComponentBase.register_type(OptimizerBase, "UtilityOptimizer")
class UtilityOptimizer(OptimizerBase):
    """Rank feasible actions by expected weighted benefit per unit
    of cost."""

    type: Literal["UtilityOptimizer"] = "UtilityOptimizer"

    def optimize(self, candidates, *, weights, limits=None, epsilon=1e-9):
        limits = {} if limits is None else limits
        if (
            not isfinite(epsilon)
            or epsilon <= 0
            or not weights
            or any(
                not isfinite(v) or v < 0
                for v in [*weights.values(), *limits.values()]
            )
        ):
            raise ValueError("Invalid weights or limits")
        scores = {}
        for name, row in candidates.items():
            costs = row["costs"]
            benefits = row["benefits"]
            if (
                limits.keys() - costs.keys()
                or benefits.keys() & costs.keys()
                or weights.keys() != benefits.keys() | costs.keys()
            ):
                raise ValueError("Unaligned inputs")
            if any(not isfinite(v) or v < 0 for v in costs.values()) or any(
                not isfinite(v) for v in benefits.values()
            ):
                raise ValueError("Invalid forecast")
            if any(costs[k] > v for k, v in limits.items()):
                continue
            gain = fsum(weights[k] * v for k, v in benefits.items())
            expense = fsum(weights[k] * v for k, v in costs.items())
            if gain > 0:
                scores[name] = gain / (expense + epsilon)
        return dict(
            selected=max(scores, key=scores.get, default=None), scores=scores
        )
