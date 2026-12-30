from swarmauri_measurement_exportstrongcoverage import (
    ExportStrongCoverageMeasurement,
)
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = ExportStrongCoverageMeasurement()
value = metric.evaluate((black, black))
assert abs(value - (0)) < 1e-5
print(value)
