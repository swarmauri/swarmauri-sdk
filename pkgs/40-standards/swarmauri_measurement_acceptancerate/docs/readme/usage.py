from swarmauri_measurement_acceptancerate import AcceptanceRateMeasurement


metric = AcceptanceRateMeasurement()
value = metric.evaluate([True])
assert abs(value - (1)) < 1e-5
print(value)
