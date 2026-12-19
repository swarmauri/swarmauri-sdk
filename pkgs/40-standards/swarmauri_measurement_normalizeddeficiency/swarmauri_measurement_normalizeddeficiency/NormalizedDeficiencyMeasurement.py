from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import sqrt, fsum, isfinite
from swarmauri_core.measurements.types import Distribution
from swarmauri_base.measurements.contracts import DeficiencyMeasurementBase


@ComponentBase.register_type(
    MeasurementBase, "NormalizedDeficiencyMeasurement"
)
class NormalizedDeficiencyMeasurement(DeficiencyMeasurementBase):
    """Calculate weighted root mean square distance from complete
    quality."""

    type: Literal["NormalizedDeficiencyMeasurement"] = (
        "NormalizedDeficiencyMeasurement"
    )
    unit: str = "fraction"

    def evaluate(
        self, quality: Distribution, weights: Distribution | None = None
    ) -> float:
        q = tuple(quality)
        w = tuple(weights) if weights is not None else (1,) * len(q)
        if (
            any(not 0 <= x <= 1 for x in q)
            or any(not isfinite(v) or v < 0 for v in w)
            or not any(w)
        ):
            raise ValueError(
                "Expected quality fractions and positive total weight"
            )
        self.value = sqrt(
            fsum(v * (1 - x) ** 2 for x, v in zip(q, w, strict=True)) / fsum(w)
        )
        return self.value
