from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.optimizers import OptimizerBase, DecisionOptimizerBase
from swarmauri_base.optimizers.decisions import (
    OptimizationDecision,
    OptimizationContext,
    decide,
)
from random import Random
from swarmauri_base.fitness.selection import rank
from swarmauri_selector_elitist import ElitistSelector


@ComponentBase.register_type(OptimizerBase, "GeneticOptimizer")
class GeneticOptimizer(
    DecisionOptimizerBase[OptimizationContext, OptimizationDecision]
):
    """Choose elite survivors and seed tournament mating with crossover."""

    type: Literal["GeneticOptimizer"] = "GeneticOptimizer"

    def decide(self, request: OptimizationContext) -> OptimizationDecision:
        ids = ElitistSelector().select(request.selection()).ids
        rng = Random(request.seed)
        rows = [v for v in request.selection().eligible() if v.id in ids]

        def draw():
            return min(rng.sample(rows, min(2, len(rows))), key=rank).id

        parents = tuple(draw() for _ in ids)
        pairs = tuple(
            (p, rng.choice([x for x in ids if x != p]))
            for p in parents
            if len(ids) > 1 and rng.random() < request.crossover_rate
        )
        return decide(request, ids, parents, pairs)
