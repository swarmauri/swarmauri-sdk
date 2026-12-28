import swarmauri_evaluationrecords_default as default_records
from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.dimensions import DimensionEvaluatorBase
from swarmauri_measurement_redundancy import RedundancyMeasurement


@ComponentBase.register_type(StructuredEvaluatorBase, "RedundancyEvaluator")
class RedundancyEvaluator(DimensionEvaluatorBase):
    """Compute redundancy across supplied observations."""

    records = default_records

    type: Literal["RedundancyEvaluator"] = "RedundancyEvaluator"
    dimension: ClassVar[str] = "redundancy"
    measurement: ClassVar[type] = RedundancyMeasurement
    action: ClassVar[str] = "Consolidate the unintended duplicate"
