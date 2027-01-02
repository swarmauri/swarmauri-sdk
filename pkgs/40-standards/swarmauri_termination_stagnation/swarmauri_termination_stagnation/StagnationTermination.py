from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.termination_criteria.TerminationCriterionBase import (
    TerminationCriterionBase,
)
from swarmauri_base.termination_criteria.progress import Progress


@ComponentBase.register_type(TerminationCriterionBase, "StagnationTermination")
class StagnationTermination(TerminationCriterionBase[Progress, bool]):
    """Stop when the recent window fails to improve the prior maximum."""

    type: Literal["StagnationTermination"] = "StagnationTermination"

    def stop(self, request: Progress) -> bool:
        n = request.window
        return (
            len(request.history) > n
            and max(request.history[-n:])
            <= max(request.history[:-n]) + request.tolerance
        )
