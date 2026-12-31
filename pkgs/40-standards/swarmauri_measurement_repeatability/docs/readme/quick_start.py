from swarmauri_measurement_repeatability import RepeatabilityMeasurement


metric = RepeatabilityMeasurement()
value = metric.evaluate([(b"x", b"x")])
assert abs(value - (1)) < 1e-5
print(value)
