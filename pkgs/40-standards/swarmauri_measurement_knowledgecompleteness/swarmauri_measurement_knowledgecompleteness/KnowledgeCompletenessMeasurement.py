from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.knowledge_archives.observations import (
    aligned,
    gaps,
)
from swarmauri_core.measurements.types import History
from swarmauri_base.measurements.contracts import (
    HistoryCoverageMeasurementBase,
)


@ComponentBase.register_type(
    MeasurementBase, "KnowledgeCompletenessMeasurement"
)
class KnowledgeCompletenessMeasurement(HistoryCoverageMeasurementBase):
    """Measure the share of criteria ever demonstrated in aligned
    history."""

    type: Literal["KnowledgeCompletenessMeasurement"] = (
        "KnowledgeCompletenessMeasurement"
    )
    unit: str = "fraction"

    def evaluate(self, history: History) -> float:
        rows = aligned(history)
        g = gaps(rows)
        self.value = len(g["demonstrated"]) / len(rows[0])
        return self.value
