from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.FractionMeasurementBase import (
    FractionMeasurementBase,
)
from swarmauri_base.measurements.contracts import FlagPairMeasurementBase


@ComponentBase.register_type(MeasurementBase, "RedundancyMeasurement")
class RedundancyMeasurement(FlagPairMeasurementBase):
    """Compute redundancy across supplied observations."""

    type: Literal["RedundancyMeasurement"] = "RedundancyMeasurement"
    adverse: ClassVar[bool] = True

    @staticmethod
    def event(duplicate, intentional) -> bool:
        return FractionMeasurementBase.flag(duplicate) & (
            not FractionMeasurementBase.flag(intentional)
        )
