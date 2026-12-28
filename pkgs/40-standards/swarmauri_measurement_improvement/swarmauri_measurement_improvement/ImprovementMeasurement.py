from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.knowledge_archives.observations import (
    aligned,
    passed,
)
from swarmauri_core.measurements.types import History
from swarmauri_base.measurements.contracts import RevisionRateMeasurementBase


@ComponentBase.register_type(MeasurementBase, "ImprovementMeasurement")
class ImprovementMeasurement(RevisionRateMeasurementBase):
    """Measure the share of prior failures repaired by the latest
    change."""

    type: Literal["ImprovementMeasurement"] = "ImprovementMeasurement"
    unit: str = "fraction"

    def evaluate(self, history: History) -> float | None:
        rows = aligned(history)
        if len(rows) < 2:
            raise ValueError("Expected at least two revisions")
        if any(None in r.values() for r in rows[-2:]):
            self.value = None
            return None
        a, b = map(passed, rows[-2:])
        failed = rows[-2].keys() - a
        self.value = len(b - a) / len(failed) if failed else None
        return self.value
