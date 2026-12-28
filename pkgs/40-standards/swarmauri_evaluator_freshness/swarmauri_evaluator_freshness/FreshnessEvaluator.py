import swarmauri_evaluationrecords_default as default_records
from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.dimensions import DimensionEvaluatorBase
from swarmauri_measurement_freshness import FreshnessMeasurement


@ComponentBase.register_type(StructuredEvaluatorBase, "FreshnessEvaluator")
class FreshnessEvaluator(DimensionEvaluatorBase):
    """Compute freshness across supplied observations."""

    records = default_records

    type: Literal["FreshnessEvaluator"] = "FreshnessEvaluator"
    dimension: ClassVar[str] = "freshness"
    measurement: ClassVar[type] = FreshnessMeasurement
    action: ClassVar[str] = "Refresh the expired observation"
