from swarmauri_measurement_errorcorrectionrate import (
    ErrorCorrectionRateMeasurement,
)


metric = ErrorCorrectionRateMeasurement()
value = metric.evaluate((b"ab", b"cd", b"ad"))
assert abs(value - (0.5)) < 1e-5
print(value)
