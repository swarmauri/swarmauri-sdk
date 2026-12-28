import swarmauri_evaluationrecords_default as default_records
from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.dimensions import DimensionEvaluatorBase
from swarmauri_measurement_verifiability import VerifiabilityMeasurement


@ComponentBase.register_type(StructuredEvaluatorBase, "VerifiabilityEvaluator")
class VerifiabilityEvaluator(DimensionEvaluatorBase):
    """Compute verifiability across supplied observations."""

    records = default_records

    type: Literal["VerifiabilityEvaluator"] = "VerifiabilityEvaluator"
    dimension: ClassVar[str] = "verifiability"
    measurement: ClassVar[type] = VerifiabilityMeasurement
    action: ClassVar[str] = "Obtain independent reproduction of the claim"
