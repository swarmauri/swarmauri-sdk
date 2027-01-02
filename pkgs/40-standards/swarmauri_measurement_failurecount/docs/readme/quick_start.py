from swarmauri_measurement_failurecount import FailureCountMeasurement


metric = FailureCountMeasurement()
value = metric.evaluate([True, False])
assert abs(value - (1)) < 1e-5
print(value)
