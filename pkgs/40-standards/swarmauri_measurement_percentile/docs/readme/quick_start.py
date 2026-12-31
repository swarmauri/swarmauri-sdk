from swarmauri_measurement_percentile import PercentileMeasurement


metric = PercentileMeasurement()
value = metric.evaluate([1, 3])
assert abs(value - (2)) < 1e-5
print(value)
