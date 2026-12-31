from swarmauri_measurement_opacityconsistency import (
    OpacityConsistencyMeasurement,
)


metric = OpacityConsistencyMeasurement()
value = metric.evaluate([(0.5, 0.25)])
assert abs(value - (0.75)) < 1e-5
print(value)
