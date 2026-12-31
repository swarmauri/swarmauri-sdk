from swarmauri_measurement_msssim import MSSSIMMeasurement
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = MSSSIMMeasurement()
value = metric.evaluate((black, white))
assert abs(value - (0.29295045)) < 1e-5
print(value)
