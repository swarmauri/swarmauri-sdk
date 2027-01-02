from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.recombinators.RecombinatorBase import RecombinatorBase
from swarmauri_base.programs.variation import Edit, Text


@ComponentBase.register_type(RecombinatorBase, "AlternatingCrossover")
class AlternatingCrossover(RecombinatorBase[Edit, Text]):
    """Take even positions from the first parent and odd from the second."""

    type: Literal["AlternatingCrossover"] = "AlternatingCrossover"

    def combine(self, request: Edit) -> Text:
        a, b = request.parent, request.other
        if (
            b is None
            or a.id == b.id
            or len(a.program) != len(b.program)
            or len(a.program) < 2
        ):
            raise ValueError("Expected two distinct aligned parents")
        return request.child(
            tuple(
                x if i % 2 == 0 else b.program[i]
                for i, x in enumerate(a.program)
            ),
            "alternating",
        )
