from swarmauri_measurement_noisesurvival import NoiseSurvivalMeasurement


metric = NoiseSurvivalMeasurement()
value = metric.evaluate([(b"id", b"id")])
assert abs(value - (1)) < 1e-5
print(value)
