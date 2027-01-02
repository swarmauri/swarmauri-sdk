from swarmauri_measurement_screenshotsurvival import (
    ScreenshotSurvivalMeasurement,
)


metric = ScreenshotSurvivalMeasurement()
value = metric.evaluate([(b"id", None), (b"id", b"id")])
assert abs(value - (0.5)) < 1e-5
print(value)
