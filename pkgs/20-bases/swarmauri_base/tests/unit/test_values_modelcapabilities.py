from pathlib import Path
from runpy import run_path

import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.models.IModelCapabilities import IModelCapabilities
from swarmauri_base.models import ModelCapabilities

pytestmark = pytest.mark.unit


def test_value_contract():
    assert isinstance(ModelCapabilities(), IModelCapabilities)
    assert not issubclass(ModelCapabilities, ComponentBase)


@pytest.mark.parametrize("file", ["usage.py", "quick_start.py"])
def test_examples(file):
    run_path(
        str(Path(__file__).parents[2] / "docs/values/modelcapabilities" / file)
    )
