from swarmauri_base.programs.variation import Candidate, Option, Plan
from swarmauri_mutator_instruction_append import AppendMutator
from swarmauri_mutator_instruction_delete import DeleteMutator
from swarmauri_mutationstrategy_exhaustive import ExhaustiveMutationStrategy
from swarmauri_mutationstrategy_failure_directed import (
    FailureDirectedMutationStrategy,
)
from swarmauri_mutationstrategy_weighted import WeightedMutationStrategy
from swarmauri_mutationstrategy_adaptive import AdaptiveMutationStrategy


def test_fanout():
    p = Candidate("p", ("A",))
    a = Option(AppendMutator(), "B", weight=0)
    b = Option(AppendMutator(), "C", failures=3)
    plan = Plan((p,), (a, a, b, Option(DeleteMutator())), seed=3)
    run = ExhaustiveMutationStrategy().generate
    x = run(plan)
    assert x == run(plan) and (x.attempted, x.duplicates, x.invalid) == (
        4,
        1,
        1,
    )
    assert (
        len(x.children) == 2
        and x.children[0].parents == ("p",)
        and p.program == ("A",)
    )
    assert (
        FailureDirectedMutationStrategy().generate(plan).children[0].edit
        == "C"
    )
    assert (
        WeightedMutationStrategy()
        .generate(Plan((p,), (a, b)))
        .children[0]
        .edit
        == "C"
    )
    assert AdaptiveMutationStrategy().generate(
        plan
    ) == AdaptiveMutationStrategy().generate(plan)
