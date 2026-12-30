from swarmauri_measurement_rocauc import ROCAUCMeasurement


metric = ROCAUCMeasurement()
value = metric.evaluate([(True, 0.5), (False, 0.5)])
assert abs(value - (0.5)) < 1e-5
print(value)
