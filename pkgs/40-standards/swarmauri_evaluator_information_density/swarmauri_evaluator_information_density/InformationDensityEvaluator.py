from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_measurement_information_density import (
    InformationDensityMeasurement,
)
from swarmauri_base.evaluators.minimum import check_minimum


@ComponentBase.register_type(
    StructuredEvaluatorBase, "InformationDensityEvaluator"
)
class InformationDensityEvaluator(StructuredEvaluatorBase):
    """Assess information density against a minimum."""

    type: Literal["InformationDensityEvaluator"] = (
        "InformationDensityEvaluator"
    )

    def evaluate(self, subject: tuple, *, minimum: float = 0.0):
        return check_minimum(
            InformationDensityMeasurement().evaluate, subject, minimum
        )
