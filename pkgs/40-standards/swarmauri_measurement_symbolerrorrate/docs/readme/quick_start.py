from swarmauri_measurement_symbolerrorrate import SymbolErrorRateMeasurement


metric = SymbolErrorRateMeasurement()
value = metric.evaluate((b"a", b"c"))
assert abs(value - (1)) < 1e-5
print(value)
