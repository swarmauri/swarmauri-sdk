from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.knowledge_archives.observations import (
    aligned,
    gaps,
)
from swarmauri_core.measurements.types import History
from swarmauri_base.measurements.contracts import RevisionCountMeasurementBase


@ComponentBase.register_type(MeasurementBase, "ReconciliationGapMeasurement")
class ReconciliationGapMeasurement(RevisionCountMeasurementBase):
    """Count current failures with a successful reference revision."""

    type: Literal["ReconciliationGapMeasurement"] = (
        "ReconciliationGapMeasurement"
    )
    unit: str = "count"

    def evaluate(self, history: History) -> int:
        rows = aligned(history)
        g = gaps(rows)
        self.value = len(g["reconciliation"])
        return self.value
