from swarmauri_measurement_repeatability import RepeatabilityMeasurement


metric = RepeatabilityMeasurement()
value = metric.evaluate([(b"x", b"y")])
assert abs(value - (0)) < 1e-5
print(value)
