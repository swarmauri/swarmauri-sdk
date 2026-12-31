from swarmauri_measurement_deltae import DeltaEMeasurement
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = DeltaEMeasurement()
value = metric.evaluate((black, white))
assert abs(value - (100)) < 1e-5
print(value)
