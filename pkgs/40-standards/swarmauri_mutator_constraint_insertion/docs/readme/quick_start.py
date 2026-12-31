from swarmauri_mutator_constraint_insertion import ConstraintInsertionMutator
from swarmauri_base.programs.variation import Candidate, Edit

print(
    " ".join(
        ConstraintInsertionMutator()
        .mutate(Edit(Candidate("p", ("A", "B")), "C"))
        .program
    )
)
