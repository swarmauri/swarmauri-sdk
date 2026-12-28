import swarmauri_evaluationrecords_default as default_records
from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.dimensions import DimensionEvaluatorBase
from swarmauri_measurement_conformance import ConformanceMeasurement


@ComponentBase.register_type(StructuredEvaluatorBase, "ConformanceEvaluator")
class ConformanceEvaluator(DimensionEvaluatorBase):
    """Compute conformance across supplied observations."""

    records = default_records

    type: Literal["ConformanceEvaluator"] = "ConformanceEvaluator"
    dimension: ClassVar[str] = "conformance"
    measurement: ClassVar[type] = ConformanceMeasurement
    action: ClassVar[str] = "Correct the policy violation"
