from swarmauri_measurement_rotationsurvival import RotationSurvivalMeasurement


metric = RotationSurvivalMeasurement()
value = metric.evaluate([(b"id", b"id")])
assert abs(value - (1)) < 1e-5
print(value)
