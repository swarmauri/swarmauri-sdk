from importlib.metadata import distribution
import pytest
from swarmauri_factory_agent import AgentFactory


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_factory_agent")
    assert package.version == "0.1.0"
    assert callable(AgentFactory)
    assert [
        ep.load()
        for ep in package.entry_points
        if ep.group == "swarmauri.factories"
    ] == [AgentFactory]
