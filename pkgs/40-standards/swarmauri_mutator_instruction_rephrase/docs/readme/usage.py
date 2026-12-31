from swarmauri_mutator_instruction_rephrase import RephraseMutator
from swarmauri_base.programs.variation import Candidate, Edit

print(
    " ".join(
        RephraseMutator().mutate(Edit(Candidate("p", ("A", "B")), "C")).program
    )
)
