from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from swarmauri_base.fitness.population import Study, outcomes


@ComponentBase.register_type(
    MeasurementBase, "MutationImprovementMagnitudeMeasurement"
)
class MutationImprovementMagnitudeMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    type: Literal["MutationImprovementMagnitudeMeasurement"] = (
        "MutationImprovementMagnitudeMeasurement"
    )
    unit: str = "utility"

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
            delta[0]
            for child, kind, delta in outcomes(study)
            if kind == "beneficial"
        ]
        return sum(values) / len(values) if values else None

    evaluate = calculate
