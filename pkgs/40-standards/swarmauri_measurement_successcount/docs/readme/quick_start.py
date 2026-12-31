from swarmauri_measurement_successcount import SuccessCountMeasurement


metric = SuccessCountMeasurement()
value = metric.evaluate([True, False])
assert abs(value - (1)) < 1e-5
print(value)
