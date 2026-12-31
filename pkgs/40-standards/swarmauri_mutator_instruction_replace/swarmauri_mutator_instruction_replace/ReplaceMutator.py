from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.mutators.MutatorBase import MutatorBase
from swarmauri_base.programs.variation import Edit, Text


@ComponentBase.register_type(MutatorBase, "ReplaceMutator")
class ReplaceMutator(MutatorBase[Edit, Text]):
    """Apply replace to an immutable sequence."""

    type: Literal["ReplaceMutator"] = "ReplaceMutator"

    operation: ClassVar[str] = "replace"

    def mutate(self, request: Edit) -> Text:
        lines = request.parent.program
        i = request.index
        if not 0 <= i < len(lines) or request.other is not None:
            raise ValueError("Invalid mutation input")
        return request.child(
            lines[:i] + (request.text,) + lines[i + 1 :], "replace"
        )
