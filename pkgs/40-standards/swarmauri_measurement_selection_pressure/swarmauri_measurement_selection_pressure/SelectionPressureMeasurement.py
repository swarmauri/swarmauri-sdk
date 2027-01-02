from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from swarmauri_base.fitness.population import Study


@ComponentBase.register_type(MeasurementBase, "SelectionPressureMeasurement")
class SelectionPressureMeasurement(MeasurementBase, MeasurementCalculateMixin):
    type: Literal["SelectionPressureMeasurement"] = (
        "SelectionPressureMeasurement"
    )
    unit: str = "ratio"

    def calculate(self, study: Study) -> float | None:
        value = self.observe(study)
        if value is None:
            self.value = None
        else:
            self.update(value)
        return value

    @staticmethod
    def observe(study: Study) -> float | None:
        rows = study.rows
        return (
            len(rows) / len(set(study.survivors)) if study.survivors else None
        )

    evaluate = calculate
