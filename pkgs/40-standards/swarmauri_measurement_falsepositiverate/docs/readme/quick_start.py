from swarmauri_measurement_falsepositiverate import (
    FalsePositiveRateMeasurement,
)


metric = FalsePositiveRateMeasurement()
value = metric.evaluate([b"a", None])
assert abs(value - (0.5)) < 1e-5
print(value)
