import swarmauri_evaluationrecords_default as default_records
from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.dimensions import DimensionEvaluatorBase
from swarmauri_measurement_consistency import ConsistencyMeasurement


@ComponentBase.register_type(StructuredEvaluatorBase, "ConsistencyEvaluator")
class ConsistencyEvaluator(DimensionEvaluatorBase):
    """Compute consistency across supplied observations."""

    records = default_records

    type: Literal["ConsistencyEvaluator"] = "ConsistencyEvaluator"
    dimension: ClassVar[str] = "consistency"
    measurement: ClassVar[type] = ConsistencyMeasurement
    action: ClassVar[str] = "Reconcile conflicting representations"
