from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from swarmauri_base.fitness.population import Study, outcomes


@ComponentBase.register_type(
    MeasurementBase, "CostAdjustedImprovementMeasurement"
)
class CostAdjustedImprovementMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    type: Literal["CostAdjustedImprovementMeasurement"] = (
        "CostAdjustedImprovementMeasurement"
    )
    unit: str = "utility/cost"

    def calculate(self, study: Study) -> float | None:
        value = self.observe(study)
        if value is None:
            self.value = None
        else:
            self.update(value)
        return value

    @staticmethod
    def observe(study: Study) -> float | None:

        values = [
            delta[0] / child.cost
            for child, kind, delta in outcomes(study)
            if child.cost
        ]
        return sum(values) / len(values) if values else None

    evaluate = calculate
