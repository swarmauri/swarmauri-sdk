from swarmauri_measurement_rocauc import ROCAUCMeasurement


metric = ROCAUCMeasurement()
value = metric.evaluate([(True, 1), (False, 0)])
assert abs(value - (1)) < 1e-5
print(value)
