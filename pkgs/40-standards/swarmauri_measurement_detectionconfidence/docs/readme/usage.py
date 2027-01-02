from swarmauri_measurement_detectionconfidence import (
    DetectionConfidenceMeasurement,
)


metric = DetectionConfidenceMeasurement()
value = metric.evaluate([0])
assert abs(value - (0)) < 1e-5
print(value)
