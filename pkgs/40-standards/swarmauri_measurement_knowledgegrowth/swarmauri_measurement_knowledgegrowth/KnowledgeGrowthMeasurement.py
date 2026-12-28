from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.knowledge_archives.observations import (
    aligned,
    passed,
)
from swarmauri_core.measurements.types import History
from swarmauri_base.measurements.contracts import RevisionCountMeasurementBase


@ComponentBase.register_type(MeasurementBase, "KnowledgeGrowthMeasurement")
class KnowledgeGrowthMeasurement(RevisionCountMeasurementBase):
    """Count newly demonstrated criteria in the latest revision."""

    type: Literal["KnowledgeGrowthMeasurement"] = "KnowledgeGrowthMeasurement"
    unit: str = "count"

    def evaluate(self, history: History) -> int:
        rows = aligned(history)
        self.value = len(
            passed(rows[-1]) - set().union(*(passed(r) for r in rows[:-1]))
        )
        return self.value
