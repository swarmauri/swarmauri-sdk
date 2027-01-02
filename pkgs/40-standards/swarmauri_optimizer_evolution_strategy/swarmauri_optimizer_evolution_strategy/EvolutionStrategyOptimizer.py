from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.optimizers import OptimizerBase, DecisionOptimizerBase
from swarmauri_base.optimizers.decisions import (
    OptimizationDecision,
    OptimizationContext,
    decide,
)
from swarmauri_selector_elitist import ElitistSelector


@ComponentBase.register_type(OptimizerBase, "EvolutionStrategyOptimizer")
class EvolutionStrategyOptimizer(
    DecisionOptimizerBase[OptimizationContext, OptimizationDecision]
):
    """Use plus selection on parents and offspring with objective
    priority."""

    type: Literal["EvolutionStrategyOptimizer"] = "EvolutionStrategyOptimizer"

    def decide(self, request: OptimizationContext) -> OptimizationDecision:
        return decide(
            request, ElitistSelector().select(request.selection()).ids
        )
