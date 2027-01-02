from swarmauri_measurement_falsepositiveconfidence import (
    FalsePositiveConfidenceMeasurement,
)


metric = FalsePositiveConfidenceMeasurement()
value = metric.evaluate((0, 1))
assert abs(value - (0.975)) < 1e-5
print(value)
