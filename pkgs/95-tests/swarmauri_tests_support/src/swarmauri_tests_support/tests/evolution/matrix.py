"""Swap optimizers and mutation strategies across typed engines."""

import pytest
from swarmauri_mutationstrategy_exhaustive import ExhaustiveMutationStrategy
from swarmauri_mutationstrategy_weighted import WeightedMutationStrategy
from swarmauri_mutationstrategy_failure_directed import (
    FailureDirectedMutationStrategy,
)
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.programs.variation import Candidate, Option
from swarmauri_base.evolution.session import Answer, Experiment, run
from swarmauri_archive_pareto import ParetoArchive
from swarmauri_mutator_instruction_append import AppendMutator
from swarmauri_mutator_instruction_prepend import PrependMutator
from swarmauri_mutationstrategy_uniform import UniformMutationStrategy
from swarmauri_mutationstrategy_adaptive import AdaptiveMutationStrategy
from swarmauri_recombinator_instruction_crossover import InstructionCrossover
from swarmauri_optimizer_evolution_strategy import EvolutionStrategyOptimizer
from swarmauri_optimizer_genetic import GeneticOptimizer
from swarmauri_optimizer_nsga2 import NSGAIIOptimizer
from swarmauri_optimizer_hill_climbing import HillClimbingOptimizer
from swarmauri_evolution_generational import GenerationalEvolution
from swarmauri_evolution_steady_state import SteadyStateEvolution
from swarmauri_analyzer_mutation_effectiveness import (
    MutationEffectivenessAnalyzer,
)


@pytest.mark.parametrize(
    "opt",
    [
        EvolutionStrategyOptimizer,
        GeneticOptimizer,
        NSGAIIOptimizer,
        HillClimbingOptimizer,
    ],
)
@pytest.mark.parametrize(
    "engine", [GenerationalEvolution, SteadyStateEvolution]
)
@pytest.mark.parametrize(
    "strategy",
    [
        UniformMutationStrategy,
        AdaptiveMutationStrategy,
        ExhaustiveMutationStrategy,
        WeightedMutationStrategy,
        FailureDirectedMutationStrategy,
    ],
)
def test_design(opt, engine, strategy):
    objectives = (
        Objective("coverage", "count"),
        Objective("length", "words", "min"),
    )
    exp = Experiment(
        "test",
        objectives,
        ("m1", "m2"),
        ("a", "b"),
        opt(),
        strategy(),
        (Option(AppendMutator(), "A"), Option(PrependMutator(), "B")),
        ParetoArchive(),
        size=1 if opt == HillClimbingOptimizer else 2,
        offspring=3,
        seed=22,
        generations=3,
        crossover=InstructionCrossover(),
        analyze=lambda study: (
            MutationEffectivenessAnalyzer().analyze(study),
        ),
    )

    def score(work):
        lines = work.candidate.program
        return Answer(work, Fitness(objectives, (len(set(lines)), len(lines))))

    initial = exp.start((Candidate("seed", ("X", "Y")),))
    state = run(engine(), exp, initial, score)
    assert state.reason == "generation_limit" and state.generation == 3
    assert state == run(engine(), exp, initial, score)
    assert state.archive.members and len(state.history) == 4
    assert all(item.fitness.feasible for item in state.scores)
