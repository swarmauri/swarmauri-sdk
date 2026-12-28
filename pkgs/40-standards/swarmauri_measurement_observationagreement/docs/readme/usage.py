from swarmauri_measurement_observationagreement import (
    ObservationAgreementMeasurement,
)
from swarmauri_core.measurements.types import Observation

print(ObservationAgreementMeasurement().evaluate(Observation(True, False)))
