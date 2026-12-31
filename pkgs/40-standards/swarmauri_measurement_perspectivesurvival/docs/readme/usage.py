from swarmauri_measurement_perspectivesurvival import (
    PerspectiveSurvivalMeasurement,
)


metric = PerspectiveSurvivalMeasurement()
value = metric.evaluate([(b"id", b"id")])
assert abs(value - (1)) < 1e-5
print(value)
