"""Frozen watermark transformation recipes."""

from independent import transforms, jpeg
from swarmauri_measurement_blursurvival import BlurSurvivalMeasurement
from swarmauri_measurement_noisesurvival import NoiseSurvivalMeasurement
from swarmauri_measurement_perspectivesurvival import (
    PerspectiveSurvivalMeasurement,
)
from swarmauri_measurement_rotationsurvival import RotationSurvivalMeasurement
from swarmauri_measurement_screenshotsurvival import (
    ScreenshotSurvivalMeasurement,
)

ATTACKS = dict(
    screenshot=ScreenshotSurvivalMeasurement(),
    rotation=RotationSurvivalMeasurement(),
    noise=NoiseSurvivalMeasurement(),
    perspective=PerspectiveSurvivalMeasurement(),
    blur=BlurSurvivalMeasurement(),
)


def combined(marked):
    """Prior independent trials plus stacked display, camera and JPEG edits."""
    yield from transforms(marked)
    display = ATTACKS["screenshot"].transform
    blurred = ATTACKS["blur"].transform(marked)
    yield "blur_jpeg85", jpeg(blurred, 85)
    yield (
        "perspective_jpeg85",
        jpeg(ATTACKS["perspective"].transform(marked), 85),
    )
    yield "screenshot_jpeg85", jpeg(display(marked), 85)
    yield (
        "rotation_screenshot_jpeg85",
        jpeg(display(ATTACKS["rotation"].transform(marked)), 85),
    )
    yield "blur_screenshot_jpeg85", jpeg(display(blurred), 85)
