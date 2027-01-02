from swarmauri_mutator_instruction_append import AppendMutator
from swarmauri_base.programs.variation import Candidate, Edit

print(
    " ".join(
        AppendMutator().mutate(Edit(Candidate("p", ("A", "B")), "C")).program
    )
)
