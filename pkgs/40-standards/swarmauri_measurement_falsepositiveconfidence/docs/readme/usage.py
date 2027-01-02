from swarmauri_measurement_falsepositiveconfidence import (
    FalsePositiveConfidenceMeasurement,
)


metric = FalsePositiveConfidenceMeasurement()
value = metric.evaluate((1, 1))
assert abs(value - (1)) < 1e-5
print(value)
