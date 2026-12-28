import runpy
from importlib.metadata import distribution
from pathlib import Path

import pytest
from swarmauri_base.messages.MessageBase import MessageBase
from swarmauri_message_question import QuestionMessage, __version__

pytestmark = pytest.mark.unit


def test_variant():
    dist = distribution("swarmauri_message_question")
    assert __version__ == dist.version
    (point,) = dist.entry_points.select(
        group="swarmauri.messages", name="QuestionMessage"
    )
    assert point.load() is QuestionMessage
    assert issubclass(QuestionMessage, MessageBase)


@pytest.mark.parametrize("example", ["usage.py", "quick_start.py"])
def test_examples(example):
    runpy.run_path(str(Path(__file__).parents[2] / "docs/readme" / example))
