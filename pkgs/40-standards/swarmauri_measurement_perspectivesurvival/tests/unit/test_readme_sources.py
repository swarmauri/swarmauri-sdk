"""Check the installed distribution, examples and numerical behavior."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import pytest
from swarmauri_measurement_perspectivesurvival import (
    PerspectiveSurvivalMeasurement as Provider,
)

pytestmark = pytest.mark.unit


def test_entry_point():
    dist = distribution("swarmauri_measurement_perspectivesurvival")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.measurements", name="PerspectiveSurvivalMeasurement"
    )
    assert entry.load() is Provider


@pytest.mark.parametrize("script", ["quick_start", "usage"])
def test_examples(script):
    path = (
        Path(__file__).resolve().parents[2] / "docs/readme" / (script + ".py")
    )
    runpy.run_path(str(path))


def test_reject_empty():
    with pytest.raises((TypeError, ValueError)):
        Provider()(data=[])


def test_transform():
    from PIL import Image

    image = Image.new("RGB", (256, 256), "red")
    assert Provider.transform(image).size[0] > 0
    assert image.size == (256, 256)
