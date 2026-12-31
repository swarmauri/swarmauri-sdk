import asyncio
from swarmauri_analyzer_convergence import ConvergenceAnalyzer
from swarmauri_optimizer_genetic import GeneticOptimizer
from swarmauri_recombinator_instruction_crossover import AlternatingCrossover
from dataclasses import replace
import pytest
from swarmauri_values.executions import ExecutionSnapshot
from swarmauri_executiondriver_evolution import EvolutionDriver
from swarmauri_evolution_generational import GenerationalEvolution
from swarmauri_evolution_steady_state import SteadyStateEvolution
from swarmauri_base.evolution.session import State, run
from swarmauri_termination_convergence import ConvergenceTermination
from swarmauri_termination_stagnation import StagnationTermination
from swarmauri_termination_composite import CompositeTermination
from swarmauri_base.termination_criteria.progress import Progress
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


def score(w):
    return Answer(w, Fitness(spec.objectives, (len(w.candidate.program),)))


@pytest.mark.parametrize(
    "engine", [GenerationalEvolution(), SteadyStateEvolution()]
)
def test_resume(engine):
    experiment = replace(
        spec,
        models=("a", "b"),
        tasks=("x", "y"),
        replicates=2,
        options=spec.options + (Option(AppendMutator(), "C"),),
        offspring=2,
    )
    state = experiment.start((Candidate("p", ("A",)),))
    expected = run(engine, experiment, state, score)
    assert (
        expected.generation == 20
        and len(expected.history) == 21
        and expected.reason == "generation_limit"
    )
    assert len(expected.replies) == 8 * (
        1 + 20 * (1 if isinstance(engine, SteadyStateEvolution) else 2)
    )
    first = score(state.ask()[0])
    state = engine.step(Step(experiment, state, (first, first)))
    assert len(state.ask()) == 7
    with pytest.raises(ValueError):
        engine.step(
            Step(experiment, state, (replace(first, evidence="conflict"),))
        )
    while not state.reason:
        state = State.restore(state.checkpoint())
        state = engine.step(
            Step(
                experiment,
                state,
                tuple(score(w) for w in reversed(state.ask())),
            )
        )
    assert state == expected
    assert state == engine.step(Step(experiment, state, (first,)))


def test_stops():
    assert (
        run(
            GenerationalEvolution(),
            replace(spec, budget=2),
            replace(spec, budget=2).start((Candidate("p", ("A",)),)),
            score,
        ).reason
        == "resource_budget"
    )
    p = Progress(5, 6, (1, 1, 1, 1), checks=(True, False))
    assert ConvergenceTermination().stop(p) and StagnationTermination().stop(p)
    assert CompositeTermination().stop(p) and not CompositeTermination().stop(
        replace(p, require_all=True)
    )
    assert (
        run(
            GenerationalEvolution(),
            replace(spec, criteria=(StagnationTermination(),)),
            replace(spec, criteria=(StagnationTermination(),)).start(
                (Candidate("p", ("A",)),)
            ),
            lambda w: Answer(w, answer.fitness),
        ).generation
        == 3
    )


def test_driver():
    async def evaluate(w):
        return score(w)

    driver = EvolutionDriver(
        engine=GenerationalEvolution(), experiment=spec, evaluate_work=evaluate
    )
    snap = ExecutionSnapshot(
        "e", "task", "driver", state={"evolution": initial.checkpoint()}
    )
    result = asyncio.run(driver.step(snap))
    assert State.restore(result.state["evolution"]).generation == 1


def test_changed_design_rejected():
    with pytest.raises(ValueError):
        GenerationalEvolution().step(
            Step(replace(spec, models=("other",)), initial, (answer,))
        )


def test_feedback_and_no_silent_failures():
    exp = replace(spec, generations=4)
    done = run(
        GenerationalEvolution(),
        exp,
        exp.start((Candidate("p", ("A",)),)),
        score,
    )
    assert done.outcomes == (("append", "B", 4, 4),)
    bad = replace(
        answer,
        fitness=Fitness(spec.objectives, (1,), eligible=False),
        failures=("meaning",),
    )
    failed = GenerationalEvolution().step(Step(spec, initial, (bad,)))
    assert failed.reason == "no_feasible_candidate"
    assert failed.replies[0].failures == ("meaning",)


@pytest.mark.parametrize(
    "engine", [GenerationalEvolution(), SteadyStateEvolution()]
)
def test_warmup_and_rejected_crossovers(engine):
    slopes = []

    def analyze(study):
        result = ConvergenceAnalyzer().analyze(study)
        slopes.append(dict(result.measures)["slope"])
        return (result,)

    experiment = replace(
        spec,
        size=2,
        generations=2,
        seed=1,
        analyze=analyze,
        crossover=AlternatingCrossover(),
        optimizer=GeneticOptimizer(),
    )
    start = experiment.start(
        (Candidate("a", ("A", "B")), Candidate("b", ("a", "b", "c")))
    )
    first = engine.step(
        Step(experiment, start, tuple(map(score, start.ask())))
    )
    assert first.invalid > 0 and first.attempted > first.invalid
    assert first.ask()
    finished = run(engine, experiment, first, score)
    assert finished.reason == "generation_limit"
    assert slopes[:2] == [None, None]
    assert slopes[2] is not None
