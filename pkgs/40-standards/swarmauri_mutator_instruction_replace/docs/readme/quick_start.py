from swarmauri_mutator_instruction_replace import ReplaceMutator
from swarmauri_base.programs.variation import Candidate, Edit

print(
    " ".join(
        ReplaceMutator().mutate(Edit(Candidate("p", ("A", "B")), "C")).program
    )
)
