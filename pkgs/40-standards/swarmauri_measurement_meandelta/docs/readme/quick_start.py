from swarmauri_measurement_meandelta import MeanDeltaMeasurement
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = MeanDeltaMeasurement()
value = metric.evaluate((black, white))
assert abs(value - (255)) < 1e-5
print(value)
