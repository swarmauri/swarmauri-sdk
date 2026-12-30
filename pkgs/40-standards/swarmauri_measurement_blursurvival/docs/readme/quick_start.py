from swarmauri_measurement_blursurvival import BlurSurvivalMeasurement


metric = BlurSurvivalMeasurement()
value = metric.evaluate([(b"id", None), (b"id", b"id")])
assert abs(value - (0.5)) < 1e-5
print(value)
