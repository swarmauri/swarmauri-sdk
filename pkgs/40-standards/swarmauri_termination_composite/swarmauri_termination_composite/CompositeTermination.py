from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.termination_criteria.TerminationCriterionBase import (
    TerminationCriterionBase,
)
from swarmauri_base.termination_criteria.progress import Progress


@ComponentBase.register_type(TerminationCriterionBase, "CompositeTermination")
class CompositeTermination(TerminationCriterionBase[Progress, bool]):
    """Combine explicit stop decisions with any or all semantics."""

    type: Literal["CompositeTermination"] = "CompositeTermination"

    def stop(self, request: Progress) -> bool:
        if not request.checks:
            raise ValueError("Missing criteria")
        return (
            all(request.checks) if request.require_all else any(request.checks)
        )
