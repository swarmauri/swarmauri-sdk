from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from pydantic import Field
from itertools import islice


@ComponentBase.register_type(MeasurementBase, "HitRateAtKMeasurement")
class HitRateAtKMeasurement(MeasurementBase):
    """Measure actionable cases with a relevant item among the
    first k recommendations."""

    type: Literal["HitRateAtKMeasurement"] = "HitRateAtKMeasurement"
    unit: str = "fraction"
    k: int = Field(gt=0, strict=True)

    def evaluate(self, cases):
        hits = []
        for recommendations, relevant in cases:
            valid = set(relevant)
            if valid:
                hits.append(
                    bool(valid.intersection(islice(recommendations, self.k)))
                )
        self.value = sum(hits) / len(hits) if hits else None
        return self.value
