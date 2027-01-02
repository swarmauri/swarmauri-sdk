from swarmauri_measurement_acceptancerate import AcceptanceRateMeasurement


metric = AcceptanceRateMeasurement()
value = metric.evaluate([True, False])
assert abs(value - (0.5)) < 1e-5
print(value)
