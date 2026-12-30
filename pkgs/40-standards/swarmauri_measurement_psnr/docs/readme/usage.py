from swarmauri_measurement_psnr import PSNRMeasurement
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = PSNRMeasurement()
value = metric.evaluate((black, black))
assert value == float("inf")
print(value)
