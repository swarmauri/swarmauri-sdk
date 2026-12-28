from importlib.metadata import distribution
from pathlib import Path
from runpy import run_path

import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.models.ModelCapabilitiesBase import ModelCapabilitiesBase
from swarmauri_core.models.IModelCapabilities import IModelCapabilities
from swarmauri_modelcapabilities_default import ModelCapabilities, __version__

pytestmark = pytest.mark.unit


def test_registered_component():
    dist = distribution("swarmauri_modelcapabilities_default")
    assert dist.version == __version__
    (point,) = dist.entry_points.select(group="swarmauri.model_capabilities")
    assert point.load() is ModelCapabilities
    assert ModelCapabilities.__bases__ == (ModelCapabilitiesBase,)
    mro = ModelCapabilities.__mro__
    assert mro.index(IModelCapabilities) < mro.index(ComponentBase)
    assert mro.count(ComponentBase) == 1
    assert (
        ModelCapabilities().type
        == ModelCapabilities().resource
        == "ModelCapabilities"
    )
    assert (
        ModelCapabilities.model_fields["type"].default == "ModelCapabilities"
    )


@pytest.mark.parametrize("file", ["usage.py", "quick_start.py"])
def test_examples(file):
    run_path(str(Path(__file__).parents[2] / "docs/readme" / file))
