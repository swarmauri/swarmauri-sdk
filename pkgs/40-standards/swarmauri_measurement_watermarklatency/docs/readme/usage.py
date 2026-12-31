from swarmauri_measurement_watermarklatency import WatermarkLatencyMeasurement


metric = WatermarkLatencyMeasurement()
value = metric.evaluate((42, 42))
assert abs(value - (0)) < 1e-5
print(value)
