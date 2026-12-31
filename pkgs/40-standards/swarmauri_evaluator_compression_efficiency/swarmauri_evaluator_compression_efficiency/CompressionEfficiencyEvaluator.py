from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_measurement_compression_efficiency import (
    CompressionEfficiencyMeasurement,
)
from swarmauri_base.evaluators.minimum import check_minimum


@ComponentBase.register_type(
    StructuredEvaluatorBase, "CompressionEfficiencyEvaluator"
)
class CompressionEfficiencyEvaluator(StructuredEvaluatorBase):
    """Assess compression efficiency against a minimum."""

    type: Literal["CompressionEfficiencyEvaluator"] = (
        "CompressionEfficiencyEvaluator"
    )

    def evaluate(self, subject: tuple, *, minimum: float = 0.0):
        return check_minimum(
            CompressionEfficiencyMeasurement().evaluate, subject, minimum
        )
