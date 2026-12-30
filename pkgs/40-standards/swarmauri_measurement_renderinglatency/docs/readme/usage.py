from swarmauri_measurement_renderinglatency import RenderingLatencyMeasurement


metric = RenderingLatencyMeasurement()
value = metric.evaluate((42, 42))
assert abs(value - (0)) < 1e-5
print(value)
