from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_evaluator_instruction_adherence import (
    InstructionAdherenceEvaluator,
)


@ComponentBase.register_type(
    StructuredEvaluatorBase, "TaskFulfillmentEvaluator"
)
class TaskFulfillmentEvaluator(StructuredEvaluatorBase):
    """Check that all required task outcomes are demonstrated."""

    type: Literal["TaskFulfillmentEvaluator"] = "TaskFulfillmentEvaluator"

    def evaluate(self, subject, *, required) -> bool:
        ids = tuple(required)
        if set(subject) != set(ids) or len(ids) != len(set(ids)):
            raise ValueError("Expected exactly the required outcomes")
        return InstructionAdherenceEvaluator().evaluate(subject)
