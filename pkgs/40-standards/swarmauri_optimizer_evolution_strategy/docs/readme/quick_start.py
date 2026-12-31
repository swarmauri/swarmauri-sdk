from swarmauri_optimizer_evolution_strategy import EvolutionStrategyOptimizer
from swarmauri_base.fitness.records import Objective, Fitness
from swarmauri_base.fitness.population import Scored
from swarmauri_base.optimizers.decisions import OptimizationContext


def row(k, v):
    return Scored(k, Fitness((Objective("quality", "pt"),), (v,)))


ctx = OptimizationContext((row("p", 1),), (row("c", 2),))
print(EvolutionStrategyOptimizer().optimize(ctx).survivors[0])
