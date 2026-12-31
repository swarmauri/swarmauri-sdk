from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.mutators.MutatorBase import MutatorBase
from swarmauri_base.programs.variation import Edit, Text


@ComponentBase.register_type(MutatorBase, "RephraseMutator")
class RephraseMutator(MutatorBase[Edit, Text]):
    """Apply rephrase to an immutable sequence."""

    type: Literal["RephraseMutator"] = "RephraseMutator"

    operation: ClassVar[str] = "rephrase"

    def mutate(self, request: Edit) -> Text:
        lines = request.parent.program
        i = request.index
        if not 0 <= i < len(lines) or request.other is not None:
            raise ValueError("Invalid mutation input")
        return request.child(
            tuple(
                line.replace(lines[i], request.text)
                if line == lines[i]
                else line
                for line in lines
            ),
            "rephrase",
        )
