from importlib.metadata import distribution
import pytest
from swarmauri_toolkit_default import Toolkit


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_toolkit_default")
    assert package.version == "0.1.0"
    assert callable(Toolkit)
    assert [
        ep.load()
        for ep in package.entry_points
        if ep.group == "swarmauri.toolkits"
    ] == [Toolkit]
