import pytest
from runpy import run_path
from pathlib import Path
from importlib.metadata import distribution
from swarmauri_base.ComponentBase import ComponentBase

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "entry",
    [
        ep
        for ep in distribution("swarmauri_standard").entry_points
        if ep.module == "swarmauri_standard.records.provenance"
    ],
)
def test_contract(entry):
    leaf = entry.load()
    (base,) = leaf.__bases__
    contract, component = base.__bases__
    assert component is ComponentBase
    assert contract.__module__.startswith("swarmauri_core.")
    assert contract.__name__ == "I" + leaf.__name__
    assert leaf.__mro__.count(ComponentBase) == 1
    assert leaf.model_fields["resource"].default == leaf.__name__


@pytest.mark.parametrize("file", ["quick_start.py", "usage.py"])
def test_example(file):
    run_path(str(Path(__file__).parents[2] / "docs/records/provenance" / file))
