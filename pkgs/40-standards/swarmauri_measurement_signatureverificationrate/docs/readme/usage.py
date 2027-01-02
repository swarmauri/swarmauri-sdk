from swarmauri_measurement_signatureverificationrate import (
    SignatureVerificationRateMeasurement,
)


metric = SignatureVerificationRateMeasurement()
value = metric.evaluate([True])
assert abs(value - (1)) < 1e-5
print(value)
