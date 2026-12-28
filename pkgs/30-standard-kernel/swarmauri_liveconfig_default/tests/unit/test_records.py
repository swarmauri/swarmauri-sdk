from importlib.metadata import distribution
from pathlib import Path
from runpy import run_path

import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.live_models.LiveConfigBase import LiveConfigBase
from swarmauri_core.live_models.ILiveConfig import ILiveConfig
from swarmauri_liveconfig_default import LiveConfig, __version__

pytestmark = pytest.mark.unit


def test_registered_component():
    dist = distribution("swarmauri_liveconfig_default")
    assert dist.version == __version__
    (point,) = dist.entry_points.select(group="swarmauri.live_configs")
    assert point.load() is LiveConfig
    assert LiveConfig.__bases__ == (LiveConfigBase,)
    mro = LiveConfig.__mro__
    assert mro.index(ILiveConfig) < mro.index(ComponentBase)
    assert mro.count(ComponentBase) == 1
    assert LiveConfig().type == LiveConfig().resource == "LiveConfig"
    assert LiveConfig.model_fields["type"].default == "LiveConfig"


@pytest.mark.parametrize("file", ["usage.py", "quick_start.py"])
def test_examples(file):
    run_path(str(Path(__file__).parents[2] / "docs/readme" / file))
