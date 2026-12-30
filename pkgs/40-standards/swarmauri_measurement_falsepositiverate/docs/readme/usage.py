from swarmauri_measurement_falsepositiverate import (
    FalsePositiveRateMeasurement,
)


metric = FalsePositiveRateMeasurement()
value = metric.evaluate([None])
assert abs(value - (0)) < 1e-5
print(value)
