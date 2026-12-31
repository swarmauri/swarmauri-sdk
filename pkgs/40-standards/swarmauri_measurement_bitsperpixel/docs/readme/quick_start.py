from swarmauri_measurement_bitsperpixel import BitsPerPixelMeasurement


metric = BitsPerPixelMeasurement()
value = metric.evaluate((8, 4, 4))
assert abs(value - (0.5)) < 1e-5
print(value)
