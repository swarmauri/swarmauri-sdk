from swarmauri_mutationstrategy_failure_directed import (
    FailureDirectedMutationStrategy,
)
from swarmauri_base.programs.variation import Candidate, Option, Plan
from swarmauri_mutator_instruction_append import AppendMutator

print(
    FailureDirectedMutationStrategy()
    .generate(Plan((Candidate("p", ("A",)),), (Option(AppendMutator(), "B"),)))
    .attempted
)
