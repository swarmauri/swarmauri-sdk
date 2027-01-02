from swarmauri_mutator_instruction_reorder import ReorderMutator
from swarmauri_base.programs.variation import Candidate, Edit

print(
    " ".join(
        ReorderMutator().mutate(Edit(Candidate("p", ("A", "B")), "C")).program
    )
)
