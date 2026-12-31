from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.termination_criteria.TerminationCriterionBase import (
    TerminationCriterionBase,
)
from swarmauri_base.termination_criteria.progress import Progress


@ComponentBase.register_type(
    TerminationCriterionBase, "ResourceBudgetTermination"
)
class ResourceBudgetTermination(TerminationCriterionBase[Progress, bool]):
    """Stop when the evaluation allowance is exhausted."""

    type: Literal["ResourceBudgetTermination"] = "ResourceBudgetTermination"

    def stop(self, request: Progress) -> bool:
        return request.evaluations >= request.budget
