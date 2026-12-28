from swarmauri_core.measurements.types import IObservation
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.contracts import ObservationMeasurementBase
from swarmauri_measurementrecords_default import Observation


@ComponentBase.register_type(
    MeasurementBase, "ObservationAgreementMeasurement"
)
class ObservationAgreementMeasurement(ObservationMeasurementBase):
    """Compare one expectation with boolean evidence and preserve
    unknowns."""

    type: Literal["ObservationAgreementMeasurement"] = (
        "ObservationAgreementMeasurement"
    )
    unit: str = "fraction"

    def evaluate(self, value: IObservation) -> float | None:
        if not isinstance(value, Observation):
            raise ValueError("Require an observation")
        return (
            None
            if value.observed is None
            else float(value.observed == value.expected)
        )
