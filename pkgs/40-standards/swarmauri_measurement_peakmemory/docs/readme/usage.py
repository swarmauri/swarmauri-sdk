from swarmauri_measurement_peakmemory import PeakMemoryMeasurement


metric = PeakMemoryMeasurement()
value = metric.evaluate([0])
assert abs(value - (0)) < 1e-5
print(value)
