from swarmauri_measurement_placementaccuracy import (
    PlacementAccuracyMeasurement,
)


metric = PlacementAccuracyMeasurement()
value = metric.evaluate(((0, 0, 4, 4), (0, 0, 2, 4)))
assert abs(value - (0.5)) < 1e-5
print(value)
