from swarmauri_measurement_watermarklatency import WatermarkLatencyMeasurement


metric = WatermarkLatencyMeasurement()
value = metric.evaluate((0, 1500000))
assert abs(value - (1.5)) < 1e-5
print(value)
