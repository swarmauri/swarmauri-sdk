from pathlib import Path
from runpy import run_path

import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.live_models.ILiveCapabilities import ILiveCapabilities
from swarmauri_base.live_models import LiveCapabilities

pytestmark = pytest.mark.unit


def test_value_contract():
    assert isinstance(LiveCapabilities(), ILiveCapabilities)
    assert not issubclass(LiveCapabilities, ComponentBase)


@pytest.mark.parametrize("file", ["usage.py", "quick_start.py"])
def test_examples(file):
    run_path(
        str(Path(__file__).parents[2] / "docs/values/livecapabilities" / file)
    )
