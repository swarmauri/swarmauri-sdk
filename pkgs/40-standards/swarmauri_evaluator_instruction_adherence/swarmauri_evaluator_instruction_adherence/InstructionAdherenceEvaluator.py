from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)


@ComponentBase.register_type(
    StructuredEvaluatorBase, "InstructionAdherenceEvaluator"
)
class InstructionAdherenceEvaluator(StructuredEvaluatorBase):
    """Require all explicit instruction checks to pass."""

    type: Literal["InstructionAdherenceEvaluator"] = (
        "InstructionAdherenceEvaluator"
    )

    def evaluate(self, subject: dict) -> bool:
        if (
            not isinstance(subject, dict)
            or not subject
            or any(
                not isinstance(k, str) or not k.strip() or type(v) is not bool
                for k, v in subject.items()
            )
        ):
            raise ValueError("Expected named boolean checks")
        return all(subject.values())
