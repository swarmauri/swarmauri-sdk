import swarmauri_evaluationrecords_default as default_records
from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.dimensions import DimensionEvaluatorBase
from swarmauri_measurement_correctness import CorrectnessMeasurement


@ComponentBase.register_type(StructuredEvaluatorBase, "CorrectnessEvaluator")
class CorrectnessEvaluator(DimensionEvaluatorBase):
    """Compute correctness across supplied observations."""

    records = default_records

    type: Literal["CorrectnessEvaluator"] = "CorrectnessEvaluator"
    dimension: ClassVar[str] = "correctness"
    measurement: ClassVar[type] = CorrectnessMeasurement
    action: ClassVar[str] = "Fix the behavior and replay the assertion"
