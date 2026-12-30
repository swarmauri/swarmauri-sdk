from swarmauri_measurement_biterrorrate import BitErrorRateMeasurement


metric = BitErrorRateMeasurement()
value = metric.evaluate((b"a", b"c"))
assert abs(value - (0.125)) < 1e-5
print(value)
