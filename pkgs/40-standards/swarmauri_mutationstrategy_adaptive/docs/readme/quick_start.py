from swarmauri_mutationstrategy_adaptive import AdaptiveMutationStrategy
from swarmauri_base.programs.variation import Candidate, Option, Plan
from swarmauri_mutator_instruction_append import AppendMutator

print(
    AdaptiveMutationStrategy()
    .generate(Plan((Candidate("p", ("A",)),), (Option(AppendMutator(), "B"),)))
    .attempted
)
