from swarmauri_measurement_peakmemory import PeakMemoryMeasurement


metric = PeakMemoryMeasurement()
value = metric.evaluate([100, 400, 250])
assert abs(value - (400)) < 1e-5
print(value)
