import swarmauri_evaluationrecords_default as default_records
from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.dimensions import DimensionEvaluatorBase
from swarmauri_measurement_coverage import CoverageMeasurement


@ComponentBase.register_type(StructuredEvaluatorBase, "CoverageEvaluator")
class CoverageEvaluator(DimensionEvaluatorBase):
    """Compute coverage across supplied observations."""

    records = default_records

    type: Literal["CoverageEvaluator"] = "CoverageEvaluator"
    dimension: ClassVar[str] = "coverage"
    measurement: ClassVar[type] = CoverageMeasurement
    action: ClassVar[str] = "Exercise the uncovered unit"
