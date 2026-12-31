from swarmauri_measurement_regionalcoverage import RegionalCoverageMeasurement
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = RegionalCoverageMeasurement()
value = metric.evaluate((black, black, 4, 4))
assert abs(value - (0)) < 1e-5
print(value)
