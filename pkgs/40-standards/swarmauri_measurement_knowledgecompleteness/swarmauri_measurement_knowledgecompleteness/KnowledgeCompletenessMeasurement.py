from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.knowledge_archives.observations import (
    aligned,
    gaps,
)


@ComponentBase.register_type(
    MeasurementBase, "KnowledgeCompletenessMeasurement"
)
class KnowledgeCompletenessMeasurement(MeasurementBase):
    """Measure the share of criteria ever demonstrated in aligned
    history."""

    type: Literal["KnowledgeCompletenessMeasurement"] = (
        "KnowledgeCompletenessMeasurement"
    )
    unit: str = "fraction"

    def evaluate(self, history):
        rows = aligned(history)
        g = gaps(rows)
        self.value = len(g["demonstrated"]) / len(rows[0])
        return self.value
