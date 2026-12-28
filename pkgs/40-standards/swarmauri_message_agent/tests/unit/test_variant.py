import runpy
from importlib.metadata import distribution
from pathlib import Path

import pytest
from swarmauri_base.messages.MessageBase import MessageBase
from swarmauri_message_agent import AgentMessage, __version__

pytestmark = pytest.mark.unit


def test_variant():
    dist = distribution("swarmauri_message_agent")
    assert __version__ == dist.version
    (point,) = dist.entry_points.select(
        group="swarmauri.messages", name="AgentMessage"
    )
    assert point.load() is AgentMessage
    assert issubclass(AgentMessage, MessageBase)


@pytest.mark.parametrize("example", ["usage.py", "quick_start.py"])
def test_examples(example):
    runpy.run_path(str(Path(__file__).parents[2] / "docs/readme" / example))
