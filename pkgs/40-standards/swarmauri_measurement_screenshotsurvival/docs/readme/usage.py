from swarmauri_measurement_screenshotsurvival import (
    ScreenshotSurvivalMeasurement,
)


metric = ScreenshotSurvivalMeasurement()
value = metric.evaluate([(b"id", b"id")])
assert abs(value - (1)) < 1e-5
print(value)
