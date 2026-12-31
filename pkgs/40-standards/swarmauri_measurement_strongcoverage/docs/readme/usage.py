from swarmauri_measurement_strongcoverage import StrongCoverageMeasurement
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = StrongCoverageMeasurement()
value = metric.evaluate((black, black))
assert abs(value - (0)) < 1e-5
print(value)
