from swarmauri_measurement_extractionlatency import (
    ExtractionLatencyMeasurement,
)


metric = ExtractionLatencyMeasurement()
value = metric.evaluate((42, 42))
assert abs(value - (0)) < 1e-5
print(value)
