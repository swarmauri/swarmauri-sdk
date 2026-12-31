from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.optimizers import OptimizerBase, DecisionOptimizerBase
from swarmauri_base.optimizers.decisions import (
    OptimizationDecision,
    OptimizationContext,
    decide,
)
from random import Random
from swarmauri_evaluator_pareto import ParetoEvaluator


@ComponentBase.register_type(OptimizerBase, "NSGAIIOptimizer")
class NSGAIIOptimizer(
    DecisionOptimizerBase[OptimizationContext, OptimizationDecision]
):
    """Use nondominated sorting and crowding distance with binary
    tournaments."""

    type: Literal["NSGAIIOptimizer"] = "NSGAIIOptimizer"

    def decide(self, request: OptimizationContext) -> OptimizationDecision:
        vectors = {
            r.id: r.fitness.utilities for r in request.selection().eligible()
        }
        if not vectors:
            return decide(request, ())
        directions = ("max",) * len(next(iter(vectors.values())))
        quality = {}
        ids = []
        front_index = 0
        while vectors and len(ids) < request.size:
            front = (
                ParetoEvaluator()
                .evaluate(vectors, directions=directions)
                .members
            )
            crowd = {k: 0.0 for k in front}
            for j in range(len(directions)):
                ordered = sorted(front, key=lambda k: (vectors[k][j], k))
                low, high = ordered[0], ordered[-1]
                span = vectors[high][j] - vectors[low][j]
                if not span:
                    continue
                crowd[low] = crowd[high] = float("inf")
                for left, middle, right in zip(
                    ordered, ordered[1:], ordered[2:]
                ):
                    crowd[middle] += (
                        vectors[right][j] - vectors[left][j]
                    ) / span
            for k in front:
                quality[k] = (front_index, -crowd[k], k)
                del vectors[k]
            ids.extend(
                sorted(front, key=quality.__getitem__)[
                    : request.size - len(ids)
                ]
            )
            front_index += 1
        rng = Random(request.seed)
        parents = tuple(
            min(rng.sample(ids, min(2, len(ids))), key=quality.__getitem__)
            for _ in ids
        )
        pairs = tuple(
            (k, rng.choice([v for v in ids if v != k]))
            for k in parents
            if len(ids) > 1 and rng.random() < request.crossover_rate
        )
        return decide(request, tuple(ids), parents, pairs)
