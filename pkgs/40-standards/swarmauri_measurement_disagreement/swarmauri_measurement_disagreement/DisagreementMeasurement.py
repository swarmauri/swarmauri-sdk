from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.contracts import (
    BinaryVectorComparisonMeasurementBase,
)
from swarmauri_core.measurements.types import BinaryVector


@ComponentBase.register_type(MeasurementBase, "DisagreementMeasurement")
class DisagreementMeasurement(BinaryVectorComparisonMeasurementBase):
    """Measure disagreement on aligned boolean vectors."""

    type: Literal["DisagreementMeasurement"] = "DisagreementMeasurement"
    unit: str = "fraction"

    def evaluate(self, left: BinaryVector, right: BinaryVector) -> float:
        if (
            not left
            or len(left) != len(right)
            or any(type(x) is not bool for x in (*left, *right))
        ):
            raise ValueError("Require aligned Boolean vectors")
        return sum(a != b for a, b in zip(left, right, strict=True)) / len(
            left
        )
