from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.termination_criteria.TerminationCriterionBase import (
    TerminationCriterionBase,
)
from swarmauri_base.termination_criteria.progress import Progress


@ComponentBase.register_type(
    TerminationCriterionBase, "GenerationLimitTermination"
)
class GenerationLimitTermination(TerminationCriterionBase[Progress, bool]):
    """Stop when the last completed generation reaches the limit."""

    type: Literal["GenerationLimitTermination"] = "GenerationLimitTermination"

    def stop(self, request: Progress) -> bool:
        return request.generation >= request.limit
