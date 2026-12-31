from swarmauri_measurement_opacityconsistency import (
    OpacityConsistencyMeasurement,
)


metric = OpacityConsistencyMeasurement()
value = metric.evaluate([(0.5, 0.5)])
assert abs(value - (1)) < 1e-5
print(value)
