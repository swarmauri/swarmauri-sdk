from swarmauri_measurement_ocrreadability import OCRReadabilityMeasurement


metric = OCRReadabilityMeasurement()
value = metric.evaluate(("mark", "mar"))
assert abs(value - (0.75)) < 1e-5
print(value)
