from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from swarmauri_base.fitness.population import Study


@ComponentBase.register_type(
    MeasurementBase, "EvaluationsToImprovementMeasurement"
)
class EvaluationsToImprovementMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    type: Literal["EvaluationsToImprovementMeasurement"] = (
        "EvaluationsToImprovementMeasurement"
    )
    unit: str = "evaluations"

    def calculate(self, study: Study) -> float | None:
        value = self.observe(study)
        if value is None:
            self.value = None
        else:
            self.update(value)
        return value

    @staticmethod
    def observe(study: Study) -> float | None:

        return next(
            (
                i
                for i, x in enumerate(study.history[1:], 1)
                if x > study.history[0]
            ),
            None,
        )

    evaluate = calculate
