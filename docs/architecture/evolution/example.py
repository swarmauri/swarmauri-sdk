"""A deterministic two-model fixture. No model calls or credentials."""

from swarmauri_base.evolution.session import Answer, Experiment, Work, run
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.programs.variation import Candidate, Option
from swarmauri_base.evaluator_pools.EvaluatorPoolBase import EvaluatorPoolBase
from swarmauri_evaluator_content_evidence import Content, ContentEvidenceEvaluator
from swarmauri_archive_pareto import ParetoArchive
from swarmauri_mutator_instruction_append import AppendMutator
from swarmauri_mutationstrategy_exhaustive import ExhaustiveMutationStrategy
from swarmauri_optimizer_hill_climbing import HillClimbingOptimizer
from swarmauri_evolution_generational import GenerationalEvolution


def main():
    objectives = (
        Objective("retention", "fraction", limit=1),
        Objective("density", "claims/unit"),
    )
    exp = Experiment(
        "example-v1",
        objectives,
        ("fixture-a", "fixture-b"),
        ("delivery",),
        HillClimbingOptimizer(),
        ExhaustiveMutationStrategy(),
        (
            Option(AppendMutator(), "Preserve location."),
            Option(AppendMutator(), "Omit location."),
        ),
        ParetoArchive(),
        generations=1,
    )
    start = exp.start((Candidate("seed", ("Shorten.",)),))
    pool = EvaluatorPoolBase()
    pool.initialize()

    def evaluate(work: Work) -> Answer:
        key = work.candidate.program[-1]
        text = {
            "Shorten.": "Send the minutes to Abe at the office.",
            "Preserve location.": "Send minutes to Abe at office.",
            "Omit location.": "Send minutes to Abe.",
        }[key]
        # This fixture supplies required evidence. A real caller must
        # evaluate the output and supply verified role and location facts.
        item = Content(
            work.candidate.id, work.model, (True, "office" in text), len(text.split())
        )
        reports = pool.evaluate_batch(
            {"response": item}, {"quality": ContentEvidenceEvaluator()}
        )
        result = reports["response"]["quality"]
        fitness = Fitness.from_results(objectives, (result,))
        print(work.model, text, fitness.values, fitness.feasible)
        return Answer(work, fitness, text)

    try:
        final = run(GenerationalEvolution(), exp, start, evaluate)
    finally:
        pool.shutdown()
    print("Winner", final.population[0].program)
    assert final.population[0].program == ("Shorten.", "Preserve location.")
    assert len(final.replies) == 6


if __name__ == "__main__":
    main()
