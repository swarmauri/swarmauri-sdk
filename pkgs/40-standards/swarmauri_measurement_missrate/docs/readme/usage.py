from swarmauri_measurement_missrate import MissRateMeasurement


metric = MissRateMeasurement()
value = metric.evaluate([(b"a", b"a")])
assert abs(value - (0)) < 1e-5
print(value)
