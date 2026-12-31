from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from swarmauri_base.fitness.population import Study


@ComponentBase.register_type(MeasurementBase, "LineageSurvivalMeasurement")
class LineageSurvivalMeasurement(MeasurementBase, MeasurementCalculateMixin):
    type: Literal["LineageSurvivalMeasurement"] = "LineageSurvivalMeasurement"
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
        rows = study.rows
        parents = {p for r in rows for p in r.parents}
        alive = {p for r in rows if r.id in study.survivors for p in r.parents}
        return len(alive) / len(parents) if parents else None

    evaluate = calculate
