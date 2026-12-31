from swarmauri_measurement_tileuniformity import TileUniformityMeasurement
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = TileUniformityMeasurement()
value = metric.evaluate((black, black, 4, 4))
assert abs(value - (0)) < 1e-5
print(value)
