from swarmauri_mutator_instruction_delete import DeleteMutator
from swarmauri_base.programs.variation import Candidate, Edit

print(
    " ".join(
        DeleteMutator().mutate(Edit(Candidate("p", ("A", "B")), "C")).program
    )
)
