from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.knowledge_archives.observations import (
    aligned,
    gaps,
)


@ComponentBase.register_type(MeasurementBase, "KnowledgeGapMeasurement")
class KnowledgeGapMeasurement(MeasurementBase):
    """Count criteria disproved in every observed revision."""

    type: Literal["KnowledgeGapMeasurement"] = "KnowledgeGapMeasurement"
    unit: str = "count"

    def evaluate(self, history):
        rows = aligned(history)
        g = gaps(rows)
        self.value = len(g["knowledge"])
        return self.value
