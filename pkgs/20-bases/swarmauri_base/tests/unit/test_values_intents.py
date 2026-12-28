import pytest

from swarmauri_base.intents import Intent

pytestmark = pytest.mark.unit


def test_ambiguous_intent():
    with pytest.raises(ValueError):
        Intent("read", question="Which document?")
