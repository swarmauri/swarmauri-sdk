from swarmauri_measurement_issuerverificationrate import (
    IssuerVerificationRateMeasurement,
)


metric = IssuerVerificationRateMeasurement()
value = metric.evaluate([(False, False)])
assert abs(value - (1)) < 1e-5
print(value)
