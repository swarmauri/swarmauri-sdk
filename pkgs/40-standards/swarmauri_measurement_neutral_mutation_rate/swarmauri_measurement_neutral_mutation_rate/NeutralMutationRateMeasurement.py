from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from swarmauri_base.fitness.population import Study, outcomes


@ComponentBase.register_type(MeasurementBase, "NeutralMutationRateMeasurement")
class NeutralMutationRateMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    type: Literal["NeutralMutationRateMeasurement"] = (
        "NeutralMutationRateMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, study: Study) -> float | None:
        value = self.observe(study)
        if value is None:
            self.value = None
        else:
            self.update(value)
        return value

    @staticmethod
    def observe(study: Study) -> float | None:

        labels = [kind for child, kind, delta in outcomes(study)]
        return labels.count("neutral") / len(labels) if labels else None

    evaluate = calculate
