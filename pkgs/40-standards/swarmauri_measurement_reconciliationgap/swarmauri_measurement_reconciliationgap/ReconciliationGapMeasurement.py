from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.knowledge_archives.observations import (
    aligned,
    gaps,
)


@ComponentBase.register_type(MeasurementBase, "ReconciliationGapMeasurement")
class ReconciliationGapMeasurement(MeasurementBase):
    """Count current failures with a successful reference revision."""

    type: Literal["ReconciliationGapMeasurement"] = (
        "ReconciliationGapMeasurement"
    )
    unit: str = "count"

    def evaluate(self, history):
        rows = aligned(history)
        g = gaps(rows)
        self.value = len(g["reconciliation"])
        return self.value
