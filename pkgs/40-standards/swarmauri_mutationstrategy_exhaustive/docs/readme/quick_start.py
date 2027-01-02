from swarmauri_mutationstrategy_exhaustive import ExhaustiveMutationStrategy
from swarmauri_base.programs.variation import Candidate, Option, Plan
from swarmauri_mutator_instruction_append import AppendMutator

print(
    ExhaustiveMutationStrategy()
    .generate(Plan((Candidate("p", ("A",)),), (Option(AppendMutator(), "B"),)))
    .attempted
)
