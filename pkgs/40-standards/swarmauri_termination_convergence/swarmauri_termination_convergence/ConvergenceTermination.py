from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.termination_criteria.TerminationCriterionBase import (
    TerminationCriterionBase,
)
from swarmauri_base.termination_criteria.progress import Progress


@ComponentBase.register_type(
    TerminationCriterionBase, "ConvergenceTermination"
)
class ConvergenceTermination(TerminationCriterionBase[Progress, bool]):
    """Require sustained target attainment within a stable utility
    window."""

    type: Literal["ConvergenceTermination"] = "ConvergenceTermination"

    def stop(self, request: Progress) -> bool:
        w = request.history[-request.window :]
        return (
            len(w) == request.window
            and min(w) >= request.target
            and max(w) - min(w) <= request.tolerance
        )
