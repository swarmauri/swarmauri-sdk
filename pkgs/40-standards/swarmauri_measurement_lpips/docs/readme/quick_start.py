from swarmauri_measurement_lpips import LPIPSMeasurement
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = LPIPSMeasurement()
value = metric.evaluate((black, white))
assert value > 0
print(value)
