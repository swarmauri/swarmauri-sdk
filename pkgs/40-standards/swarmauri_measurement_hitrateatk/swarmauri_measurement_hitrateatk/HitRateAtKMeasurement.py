from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from pydantic import Field
from itertools import islice
from swarmauri_core.measurements.types import Rankings
from swarmauri_base.measurements.contracts import RankingMeasurementBase


@ComponentBase.register_type(MeasurementBase, "HitRateAtKMeasurement")
class HitRateAtKMeasurement(RankingMeasurementBase):
    """Measure actionable cases with a relevant item among the
    first k recommendations."""

    type: Literal["HitRateAtKMeasurement"] = "HitRateAtKMeasurement"
    unit: str = "fraction"
    k: int = Field(gt=0, strict=True)

    def evaluate(self, cases: Rankings) -> float | None:
        hits = []
        for recommendations, relevant in cases:
            valid = set(relevant)
            if valid:
                hits.append(
                    bool(valid.intersection(islice(recommendations, self.k)))
                )
        self.value = sum(hits) / len(hits) if hits else None
        return self.value
