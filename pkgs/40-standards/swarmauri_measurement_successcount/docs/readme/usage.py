from swarmauri_measurement_successcount import SuccessCountMeasurement


metric = SuccessCountMeasurement()
value = metric.evaluate([False])
assert abs(value - (0)) < 1e-5
print(value)
