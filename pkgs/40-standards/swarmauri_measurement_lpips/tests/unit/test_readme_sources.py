"""Check the installed distribution, examples and numerical behavior."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import pytest
from swarmauri_measurement_lpips import LPIPSMeasurement as Provider

pytestmark = pytest.mark.unit


def test_entry_point():
    dist = distribution("swarmauri_measurement_lpips")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.measurements", name="LPIPSMeasurement"
    )
    assert entry.load() is Provider


@pytest.mark.parametrize("script", ["quick_start", "usage"])
def test_examples(script):
    pytest.importorskip("lpips")
    from torch.hub import get_dir

    weights = Path(get_dir()) / "checkpoints/squeezenet1_1-b8a52dc0.pth"
    if not weights.is_file():
        pytest.skip("Cache SqueezeNet weights to run offline LPIPS examples")
    path = (
        Path(__file__).resolve().parents[2] / "docs/readme" / (script + ".py")
    )
    runpy.run_path(str(path))


def test_reject_empty():
    with pytest.raises((TypeError, ValueError)):
        Provider()(data=[])
