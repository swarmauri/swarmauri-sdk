from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_selector_constraint_budget import select_budget


@ComponentBase.register_type(
    StructuredEvaluatorBase, "ConstraintBudgetOptimizer"
)
class ConstraintBudgetOptimizer(StructuredEvaluatorBase):
    """Compatibility adapter for constraint budget selection."""

    type: Literal["ConstraintBudgetOptimizer"] = "ConstraintBudgetOptimizer"

    def evaluate(self, subject, *, costs, budget, floors):
        return select_budget(
            subject, costs=costs, budget=budget, floors=floors
        )
