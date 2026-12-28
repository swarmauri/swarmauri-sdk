from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evolution_strategies.EvolutionStrategyBase import (
    EvolutionStrategyBase,
)
from swarmauri_evolutionstrategy_deterministicfirst import (
    DeterministicFirstEvolutionStrategy,
)
from swarmauri_evaluator_convergence import ConvergenceEvaluator


@ComponentBase.register_type(
    EvolutionStrategyBase, "ConvergenceFirstEvolutionStrategy"
)
class ConvergenceFirstEvolutionStrategy(EvolutionStrategyBase):
    """Combine historical evidence into one report before invoking
    a targeted proposal callback."""

    type: Literal["ConvergenceFirstEvolutionStrategy"] = (
        "ConvergenceFirstEvolutionStrategy"
    )

    def evolve(
        self, parent, baseline, evaluate, *, history, limit, propose=None
    ):
        report = ConvergenceEvaluator().evaluate([*history, baseline])
        if report["route"] in ("inspect", "complete") or propose is None:
            return dict(
                selected=parent,
                checks=baseline,
                attempts=[],
                requested=False,
                report=report,
            )
        result = DeterministicFirstEvolutionStrategy().evolve(
            parent,
            baseline,
            evaluate,
            limit=limit,
            propose=lambda best, missing: propose(best, report),
        )
        return dict(result, report=report)
