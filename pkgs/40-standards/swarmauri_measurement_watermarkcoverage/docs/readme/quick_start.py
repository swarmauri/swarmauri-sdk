from swarmauri_measurement_watermarkcoverage import (
    WatermarkCoverageMeasurement,
)
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = WatermarkCoverageMeasurement()
value = metric.evaluate((black, white))
assert abs(value - (1)) < 1e-5
print(value)
