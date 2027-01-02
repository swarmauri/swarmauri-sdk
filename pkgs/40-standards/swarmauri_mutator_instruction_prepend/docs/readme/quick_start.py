from swarmauri_mutator_instruction_prepend import PrependMutator
from swarmauri_base.programs.variation import Candidate, Edit

print(
    " ".join(
        PrependMutator().mutate(Edit(Candidate("p", ("A", "B")), "C")).program
    )
)
