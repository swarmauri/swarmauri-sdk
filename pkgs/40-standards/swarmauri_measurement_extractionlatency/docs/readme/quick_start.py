from swarmauri_measurement_extractionlatency import (
    ExtractionLatencyMeasurement,
)


metric = ExtractionLatencyMeasurement()
value = metric.evaluate((0, 1500000))
assert abs(value - (1.5)) < 1e-5
print(value)
