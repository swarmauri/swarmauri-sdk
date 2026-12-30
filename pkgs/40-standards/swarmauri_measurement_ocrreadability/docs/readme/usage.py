from swarmauri_measurement_ocrreadability import OCRReadabilityMeasurement


metric = OCRReadabilityMeasurement()
value = metric.evaluate(("mark", ""))
assert abs(value - (0)) < 1e-5
print(value)
