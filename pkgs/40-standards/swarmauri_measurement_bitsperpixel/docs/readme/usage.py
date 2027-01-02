from swarmauri_measurement_bitsperpixel import BitsPerPixelMeasurement


metric = BitsPerPixelMeasurement()
value = metric.evaluate((32, 4, 4))
assert abs(value - (2)) < 1e-5
print(value)
