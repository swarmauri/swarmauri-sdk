from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.FractionMeasurementBase import (
    FractionMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "VerifiabilityMeasurement")
class VerifiabilityMeasurement(FractionMeasurementBase):
    """Compute verifiability across supplied observations."""

    type: Literal["VerifiabilityMeasurement"] = "VerifiabilityMeasurement"
    adverse: ClassVar[bool] = False

    @staticmethod
    def event(reproduced, independent) -> bool:
        return FractionMeasurementBase.flag(
            reproduced
        ) & FractionMeasurementBase.flag(independent)
