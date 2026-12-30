from swarmauri_measurement_blursurvival import BlurSurvivalMeasurement


metric = BlurSurvivalMeasurement()
value = metric.evaluate([(b"id", b"id")])
assert abs(value - (1)) < 1e-5
print(value)
