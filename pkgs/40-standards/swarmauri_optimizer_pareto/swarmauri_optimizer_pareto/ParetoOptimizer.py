from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.optimizers.OptimizerBase import OptimizerBase
from math import isfinite


@ComponentBase.register_type(OptimizerBase, "ParetoOptimizer")
class ParetoOptimizer(OptimizerBase):
    """Select all nondominated alternatives from aligned finite
    benefit vectors."""

    type: Literal["ParetoOptimizer"] = "ParetoOptimizer"

    def optimize(self, candidates, **constraints):
        if constraints:
            raise ValueError("Unexpected constraint")
        rows = {k: tuple(v) for k, v in candidates.items()}
        if len({len(v) for v in rows.values()}) > 1 or any(
            not v or any(x is None or not isfinite(x) for x in v)
            for v in rows.values()
        ):
            raise ValueError("Expected aligned finite scores")

        def dominates(a, b):
            return a != b and all(x >= y for x, y in zip(a, b, strict=True))

        return tuple(
            k
            for k, v in rows.items()
            if not any(dominates(u, v) for u in rows.values())
        )
