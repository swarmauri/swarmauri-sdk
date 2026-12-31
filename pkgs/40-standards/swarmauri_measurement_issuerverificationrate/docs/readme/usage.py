from swarmauri_measurement_issuerverificationrate import (
    IssuerVerificationRateMeasurement,
)


metric = IssuerVerificationRateMeasurement()
value = metric.evaluate([(True, False)])
assert abs(value - (0)) < 1e-5
print(value)
