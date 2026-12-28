from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.contracts import (
    EvaluationProfileMeasurementBase,
)
from swarmauri_core.measurements.types import EvaluationProfile


@ComponentBase.register_type(MeasurementBase, "ProfileMeanMeasurement")
class ProfileMeanMeasurement(EvaluationProfileMeasurementBase):
    """Average verified quality scores while preserving an unknown
    profile."""

    type: Literal["ProfileMeanMeasurement"] = "ProfileMeanMeasurement"
    unit: str = "fraction"

    def evaluate(self, value: EvaluationProfile) -> float | None:
        values = [x for x in value.values() if x is not None]
        if any(not 0 <= x <= 1 for x in values):
            raise ValueError("Scores must lie in [0,1]")
        return sum(values) / len(values) if values else None
