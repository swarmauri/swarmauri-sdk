from swarmauri_measurement_signatureverificationrate import (
    SignatureVerificationRateMeasurement,
)


metric = SignatureVerificationRateMeasurement()
value = metric.evaluate([True, False])
assert abs(value - (0.5)) < 1e-5
print(value)
