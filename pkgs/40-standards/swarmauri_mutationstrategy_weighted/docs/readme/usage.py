from swarmauri_mutationstrategy_weighted import WeightedMutationStrategy
from swarmauri_base.programs.variation import Candidate, Option, Plan
from swarmauri_mutator_instruction_append import AppendMutator

print(
    WeightedMutationStrategy()
    .generate(Plan((Candidate("p", ("A",)),), (Option(AppendMutator(), "B"),)))
    .attempted
)
