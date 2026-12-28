from importlib.metadata import distribution
from pathlib import Path
from runpy import run_path

import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.live_models.LiveCapabilitiesBase import (
    LiveCapabilitiesBase,
)
from swarmauri_core.live_models.ILiveCapabilities import ILiveCapabilities
from swarmauri_livecapabilities_default import LiveCapabilities, __version__

pytestmark = pytest.mark.unit


def test_registered_component():
    dist = distribution("swarmauri_livecapabilities_default")
    assert dist.version == __version__
    (point,) = dist.entry_points.select(group="swarmauri.live_capabilities")
    assert point.load() is LiveCapabilities
    assert LiveCapabilities.__bases__ == (LiveCapabilitiesBase,)
    mro = LiveCapabilities.__mro__
    assert mro.index(ILiveCapabilities) < mro.index(ComponentBase)
    assert mro.count(ComponentBase) == 1
    assert (
        LiveCapabilities().type
        == LiveCapabilities().resource
        == "LiveCapabilities"
    )
    assert LiveCapabilities.model_fields["type"].default == "LiveCapabilities"


@pytest.mark.parametrize("file", ["usage.py", "quick_start.py"])
def test_examples(file):
    run_path(str(Path(__file__).parents[2] / "docs/readme" / file))
