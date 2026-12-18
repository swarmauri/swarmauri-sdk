from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.FractionMeasurementBase import (
    FractionMeasurementBase,
)
from swarmauri_base.measurements.contracts import FlagPairMeasurementBase


@ComponentBase.register_type(MeasurementBase, "VerifiabilityMeasurement")
class VerifiabilityMeasurement(FlagPairMeasurementBase):
    """Compute verifiability across supplied observations."""

    type: Literal["VerifiabilityMeasurement"] = "VerifiabilityMeasurement"
    adverse: ClassVar[bool] = False

    @staticmethod
    def event(reproduced, independent) -> bool:
        return FractionMeasurementBase.flag(
            reproduced
        ) & FractionMeasurementBase.flag(independent)
