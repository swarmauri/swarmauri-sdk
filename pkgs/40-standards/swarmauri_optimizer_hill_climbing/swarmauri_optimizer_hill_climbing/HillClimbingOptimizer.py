from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.optimizers import OptimizerBase, DecisionOptimizerBase
from swarmauri_base.optimizers.decisions import (
    OptimizationDecision,
    OptimizationContext,
    decide,
)
from swarmauri_selector_pareto_improvement import ParetoImprovementSelector
from swarmauri_base.fitness.selection import Selection, rank


@ComponentBase.register_type(OptimizerBase, "HillClimbingOptimizer")
class HillClimbingOptimizer(
    DecisionOptimizerBase[OptimizationContext, OptimizationDecision]
):
    """Retain the incumbent until a feasible child strictly dominates
    it."""

    type: Literal["HillClimbingOptimizer"] = "HillClimbingOptimizer"

    def decide(self, request: OptimizationContext) -> OptimizationDecision:
        if request.size != 1 or len(request.population) != 1:
            raise ValueError("Hill climbing requires one incumbent")
        rows = request.selection().eligible()
        if not rows:
            return decide(request, ())
        key = request.population[0].id
        if key not in {r.id for r in rows}:
            return decide(request, (min(rows, key=rank).id,))
        choice = ParetoImprovementSelector().select(
            Selection(tuple(rows), incumbent=key)
        )
        return decide(request, choice.ids)
