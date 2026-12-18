from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.knowledge_archives.observations import (
    aligned,
    passed,
)


@ComponentBase.register_type(MeasurementBase, "KnowledgeGrowthMeasurement")
class KnowledgeGrowthMeasurement(MeasurementBase):
    """Count newly demonstrated criteria in the latest revision."""

    type: Literal["KnowledgeGrowthMeasurement"] = "KnowledgeGrowthMeasurement"
    unit: str = "count"

    def evaluate(self, history):
        rows = aligned(history)
        self.value = len(
            passed(rows[-1]) - set().union(*(passed(r) for r in rows[:-1]))
        )
        return self.value
