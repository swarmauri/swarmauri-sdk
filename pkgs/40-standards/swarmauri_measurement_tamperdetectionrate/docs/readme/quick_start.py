from swarmauri_measurement_tamperdetectionrate import (
    TamperDetectionRateMeasurement,
)


metric = TamperDetectionRateMeasurement()
value = metric.evaluate([True, False])
assert abs(value - (0.5)) < 1e-5
print(value)
