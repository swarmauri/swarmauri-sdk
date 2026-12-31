from swarmauri_optimizer_genetic import GeneticOptimizer
from swarmauri_optimizer_hill_climbing import HillClimbingOptimizer
from swarmauri_optimizer_nsga2 import NSGAIIOptimizer
from swarmauri_optimizer_evolution_strategy import EvolutionStrategyOptimizer
from swarmauri_base.optimizers.decisions import OptimizationDecision
from swarmauri_core.optimizers.IDecisionOptimizer import IDecisionOptimizer
import pytest
from swarmauri_base.fitness.records import Objective, Fitness
from swarmauri_base.fitness.population import Scored
from swarmauri_base.optimizers.decisions import OptimizationContext


def row(k, v):
    return Scored(k, Fitness((Objective("quality", "pt"),), (v,)))


ctx = OptimizationContext((row("p", 1),), (row("c", 2),))


def choose(opt: IDecisionOptimizer[OptimizationContext, OptimizationDecision]):
    return opt.decide(ctx)


@pytest.mark.parametrize(
    "op",
    [
        HillClimbingOptimizer,
        GeneticOptimizer,
        NSGAIIOptimizer,
        EvolutionStrategyOptimizer,
    ],
)
def test_swap(op):
    assert choose(op()).survivors == ("c",)
    assert (
        choose(op())
        == choose(op())
        == op().optimize(request=ctx)
        == op().optimize(candidates=ctx)
    )


def test_front():
    def point(k, x, y):
        return Scored(
            k,
            Fitness(
                (Objective("quality", "pt"), Objective("cost", "usd", "min")),
                (x, y),
            ),
        )

    a, b, c, d = (
        point("a", 1, 1),
        point("b", 2, 2),
        point("c", 3, 3),
        point("d", 1, 4),
    )
    request = OptimizationContext((a, b), (d, c), size=2, crossover_rate=1)
    ns = NSGAIIOptimizer().optimize(request)
    assert ns.survivors == ("a", "c") and len(ns.pairs) == 2
    assert (
        NSGAIIOptimizer().optimize(
            OptimizationContext((b, a), (c, d), size=2, crossover_rate=1)
        )
        == ns
    )
    ga = GeneticOptimizer().optimize(request)
    assert all(x != y for x, y in ga.pairs) and len(ga.pairs) == 2
    with pytest.raises(ValueError):
        HillClimbingOptimizer().optimize(request)
    with pytest.raises(ValueError):
        OptimizationContext((a,), (a,))
    with pytest.raises(ValueError):
        OptimizationContext((a,), (row("x", 2),))
