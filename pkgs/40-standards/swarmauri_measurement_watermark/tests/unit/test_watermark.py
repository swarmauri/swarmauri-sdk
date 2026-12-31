import math
import pytest
from PIL import Image
from swarmauri_measurement_watermark import WatermarkMeasurement


@pytest.mark.unit
def test_rates():
    measure = WatermarkMeasurement()
    assert (
        measure(
            metric="recovery", data=[(b"a", b"a"), (b"a", b"b"), (b"a", None)]
        )
        == 1 / 3
    )
    assert measure.false_positive([None, b"x"]) == 0.5
    assert measure.value == 0.5
    for method in [measure.false_positive, measure.recovery]:
        with pytest.raises(ValueError):
            method([])


@pytest.mark.unit
def test_quality():
    measure = WatermarkMeasurement()
    black = Image.new("RGB", (16, 16))
    white = Image.new("RGB", (16, 16), "white")
    assert measure(metric="psnr", data=(black, white)) == 0
    assert measure.unit == "dB"
    assert math.isinf(measure.quality(black, black, "psnr"))
    assert measure.quality(white, white, "ssim") == 1
    with pytest.raises(ValueError):
        measure.quality(white, black.resize((8, 8)), "ssim")


@pytest.mark.unit
def test_visible_scores():
    clean = Image.new("RGB", (2, 2))
    marked = clean.copy()
    marked.putpixel((0, 0), (15, 15, 15))
    marked.putpixel((1, 1), (16, 16, 16))
    measure = WatermarkMeasurement()
    assert measure.visible_scores(clean, marked) == {
        "coverage": 0.5,
        "strong_coverage": 0.25,
        "mean_delta": 15.5,
    }
    assert measure(metric="mean_delta", data=(clean, clean)) == 0
    assert measure.unit == "RGB levels"
    with pytest.raises(ValueError):
        measure.visible_scores(clean, marked.convert("RGBA"))
