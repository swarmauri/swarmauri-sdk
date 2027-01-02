from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_evaluator_claim_fidelity import ClaimFidelityEvaluator


@ComponentBase.register_type(
    StructuredEvaluatorBase, "SemanticEquivalenceEvaluator"
)
class SemanticEquivalenceEvaluator(StructuredEvaluatorBase):
    """Verify preservation of required meaning and absence of extra claims."""

    type: Literal["SemanticEquivalenceEvaluator"] = (
        "SemanticEquivalenceEvaluator"
    )

    def evaluate(self, subject, *, required, unsupported=()) -> bool:
        return (
            ClaimFidelityEvaluator()
            .evaluate(subject, required=required, unsupported=unsupported)
            .passed
        )
