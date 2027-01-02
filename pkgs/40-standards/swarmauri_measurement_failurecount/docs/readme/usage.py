from swarmauri_measurement_failurecount import FailureCountMeasurement


metric = FailureCountMeasurement()
value = metric.evaluate([True])
assert abs(value - (0)) < 1e-5
print(value)
