from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_measurement_semantic_retention import (
    SemanticRetentionMeasurement,
)
from swarmauri_base.evaluators.minimum import check_minimum


@ComponentBase.register_type(
    StructuredEvaluatorBase, "SemanticRetentionEvaluator"
)
class SemanticRetentionEvaluator(StructuredEvaluatorBase):
    """Assess semantic retention against a minimum."""

    type: Literal["SemanticRetentionEvaluator"] = "SemanticRetentionEvaluator"

    def evaluate(self, subject: tuple, *, minimum: float = 0.0):
        return check_minimum(
            SemanticRetentionMeasurement().evaluate, subject, minimum
        )
