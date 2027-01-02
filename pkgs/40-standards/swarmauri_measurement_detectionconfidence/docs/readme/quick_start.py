from swarmauri_measurement_detectionconfidence import (
    DetectionConfidenceMeasurement,
)


metric = DetectionConfidenceMeasurement()
value = metric.evaluate([-0.5, 1])
assert abs(value - (0.75)) < 1e-5
print(value)
