from swarmauri_measurement_errorcorrectionrate import (
    ErrorCorrectionRateMeasurement,
)


metric = ErrorCorrectionRateMeasurement()
value = metric.evaluate((b"ab", b"cd", b"ab"))
assert abs(value - (1)) < 1e-5
print(value)
