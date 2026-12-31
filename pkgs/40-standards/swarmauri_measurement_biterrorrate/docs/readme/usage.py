from swarmauri_measurement_biterrorrate import BitErrorRateMeasurement


metric = BitErrorRateMeasurement()
value = metric.evaluate((b"a", b"a"))
assert abs(value - (0)) < 1e-5
print(value)
