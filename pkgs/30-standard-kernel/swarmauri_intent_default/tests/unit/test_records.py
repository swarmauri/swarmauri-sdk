"""Verify record ownership, registration, and public payloads."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import inspect

import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.intents import IIntent
from swarmauri_base.intents import IntentBase
from swarmauri_intent_default import Intent

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "leaf,base,contract,group",
    [(Intent, IntentBase, IIntent, "swarmauri.intents")],
)
def test_ownership(leaf, base, contract, group):
    assert inspect.isabstract(contract)
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    (entry,) = distribution("swarmauri_intent_default").entry_points.select(
        group=group, name=leaf.__name__
    )
    assert entry.load() is leaf


@pytest.mark.parametrize("name", ["quick_start", "usage"])
def test_examples(name):
    item = runpy.run_path(
        str(Path(__file__).parents[2] / "docs" / "readme" / (name + ".py"))
    )["item"]
    assert item == item.revised()
    assert "type" not in item.to_payload()
    with pytest.raises(ValueError):
        item.type = "changed"


def test_ambiguous_intent():
    with pytest.raises(ValueError):
        Intent("read", question="Which document?")
