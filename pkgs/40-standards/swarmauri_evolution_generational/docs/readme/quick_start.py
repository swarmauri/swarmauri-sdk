from swarmauri_evolution_generational import GenerationalEvolution
from swarmauri_base.evolution.session import Answer, Experiment, Step
from swarmauri_base.programs.variation import Candidate, Option
from swarmauri_base.fitness.records import Objective, Fitness
from swarmauri_mutator_instruction_append import AppendMutator
from swarmauri_mutationstrategy_uniform import UniformMutationStrategy
from swarmauri_optimizer_evolution_strategy import EvolutionStrategyOptimizer
from swarmauri_archive_pareto import ParetoArchive

spec = Experiment(
    "example",
    (Objective("quality", "points"),),
    ("local",),
    ("example",),
    EvolutionStrategyOptimizer(),
    UniformMutationStrategy(),
    (Option(AppendMutator(), "B"),),
    ParetoArchive(),
)
initial = spec.start((Candidate("p", ("A",)),))
answer = Answer(initial.ask()[0], Fitness(spec.objectives, (1,)))
print(GenerationalEvolution().step(Step(spec, initial, (answer,))).generation)
