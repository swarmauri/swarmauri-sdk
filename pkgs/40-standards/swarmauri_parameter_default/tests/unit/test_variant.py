import runpy
from importlib.metadata import distribution
from pathlib import Path

import pytest
from swarmauri_base.tools.ParameterBase import ParameterBase
from swarmauri_parameter_default import Parameter, __version__

pytestmark = pytest.mark.unit


def test_variant():
    dist = distribution("swarmauri_parameter_default")
    assert __version__ == dist.version
    (point,) = dist.entry_points.select(
        group="swarmauri.parameters", name="Parameter"
    )
    assert point.load() is Parameter
    assert issubclass(Parameter, ParameterBase)


@pytest.mark.parametrize("example", ["usage.py", "quick_start.py"])
def test_examples(example):
    runpy.run_path(str(Path(__file__).parents[2] / "docs/readme" / example))
