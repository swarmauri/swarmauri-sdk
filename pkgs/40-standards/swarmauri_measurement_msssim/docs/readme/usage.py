from swarmauri_measurement_msssim import MSSSIMMeasurement
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = MSSSIMMeasurement()
value = metric.evaluate((black, black))
assert abs(value - (1)) < 1e-5
print(value)
