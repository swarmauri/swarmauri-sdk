from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.recombinators.RecombinatorBase import RecombinatorBase
from swarmauri_base.programs.variation import Edit, Text


@ComponentBase.register_type(RecombinatorBase, "InstructionCrossover")
class InstructionCrossover(RecombinatorBase[Edit, Text]):
    """Join the prefix of one instruction sequence to the suffix of another."""

    type: Literal["InstructionCrossover"] = "InstructionCrossover"

    def combine(self, request: Edit) -> Text:
        a, b = request.parent, request.other
        i = request.index
        if (
            b is None
            or a.id == b.id
            or not 0 < i < min(len(a.program), len(b.program))
        ):
            raise ValueError("Need two distinct parents and an interior cut")
        return request.child(a.program[:i] + b.program[i:], "crossover")
