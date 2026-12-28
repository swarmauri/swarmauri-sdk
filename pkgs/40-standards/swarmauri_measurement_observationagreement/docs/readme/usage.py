from swarmauri_measurement_observationagreement import (
    ObservationAgreementMeasurement,
)
from swarmauri_measurementrecords_default import Observation

print(ObservationAgreementMeasurement().evaluate(Observation(True, False)))
