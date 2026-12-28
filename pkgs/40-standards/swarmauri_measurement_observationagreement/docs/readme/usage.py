from swarmauri_measurement_observationagreement import (
    ObservationAgreementMeasurement,
)
from swarmauri_base.measurements import Observation

print(ObservationAgreementMeasurement().evaluate(Observation(True, False)))
