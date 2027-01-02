from swarmauri_measurement_tamperdetectionrate import (
    TamperDetectionRateMeasurement,
)


metric = TamperDetectionRateMeasurement()
value = metric.evaluate([True])
assert abs(value - (0)) < 1e-5
print(value)
