from pathlib import Path
from runpy import run_path

import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.live_models.ILiveConfig import ILiveConfig
from swarmauri_base.live_models import LiveConfig

pytestmark = pytest.mark.unit


def test_value_contract():
    assert isinstance(LiveConfig(), ILiveConfig)
    assert not issubclass(LiveConfig, ComponentBase)


@pytest.mark.parametrize("file", ["usage.py", "quick_start.py"])
def test_examples(file):
    run_path(str(Path(__file__).parents[2] / "docs/values/liveconfig" / file))
