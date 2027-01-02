from swarmauri_recombinator_instruction_crossover import InstructionCrossover
from swarmauri_base.programs.variation import Candidate, Edit

print(
    " ".join(
        InstructionCrossover()
        .combine(
            Edit(
                Candidate("a", ("A", "B")),
                index=1,
                other=Candidate("b", ("C", "D")),
            )
        )
        .program
    )
)
