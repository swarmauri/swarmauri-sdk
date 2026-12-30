from swarmauri_measurement_placementaccuracy import (
    PlacementAccuracyMeasurement,
)


metric = PlacementAccuracyMeasurement()
value = metric.evaluate(((0, 0, 4, 4), (4, 4, 8, 8)))
assert abs(value - (0)) < 1e-5
print(value)
