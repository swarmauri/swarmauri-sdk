import swarmauri_evaluationrecords_default as default_records
from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.dimensions import DimensionEvaluatorBase
from swarmauri_measurement_drift import DriftMeasurement


@ComponentBase.register_type(StructuredEvaluatorBase, "DriftEvaluator")
class DriftEvaluator(DimensionEvaluatorBase):
    """Compute drift across supplied observations."""

    records = default_records

    type: Literal["DriftEvaluator"] = "DriftEvaluator"
    dimension: ClassVar[str] = "drift"
    measurement: ClassVar[type] = DriftMeasurement
    action: ClassVar[str] = "Review the change against the approved baseline"
