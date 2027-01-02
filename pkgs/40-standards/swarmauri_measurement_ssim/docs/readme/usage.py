from swarmauri_measurement_ssim import SSIMMeasurement
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = SSIMMeasurement()
value = metric.evaluate((black, black))
assert abs(value - (1)) < 1e-5
print(value)
