from importlib.metadata import distribution
import pytest
from swarmauri_factory_resource import Factory


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_factory_resource")
    assert package.version == "0.1.0"
    assert callable(Factory)
    assert [
        ep.load()
        for ep in package.entry_points
        if ep.group == "swarmauri.factories"
    ] == [Factory]
