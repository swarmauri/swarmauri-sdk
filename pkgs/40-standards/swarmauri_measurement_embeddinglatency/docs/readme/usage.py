from swarmauri_measurement_embeddinglatency import EmbeddingLatencyMeasurement


metric = EmbeddingLatencyMeasurement()
value = metric.evaluate((42, 42))
assert abs(value - (0)) < 1e-5
print(value)
