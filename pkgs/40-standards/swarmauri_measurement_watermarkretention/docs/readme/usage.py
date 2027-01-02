from swarmauri_measurement_watermarkretention import (
    WatermarkRetentionMeasurement,
)
from PIL import Image

black = Image.new("RGB", (192, 192), "black")
white = Image.new("RGB", (192, 192), "white")

metric = WatermarkRetentionMeasurement()
value = metric.evaluate((black, white, (0, 0, 192, 192)))
assert abs(value - (1)) < 1e-5
print(value)
