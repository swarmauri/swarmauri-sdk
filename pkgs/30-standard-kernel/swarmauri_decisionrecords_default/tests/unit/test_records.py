"""Verify record ownership, registration, and public payloads."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import inspect

import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.decisions import (
    IDecision,
    IDecisionObservation,
    IPendingInteraction,
)
from swarmauri_base.decisions import (
    DecisionBase,
    DecisionObservationBase,
    PendingInteractionBase,
)
from swarmauri_decisionrecords_default import (
    Decision,
    DecisionObservation,
    PendingInteraction,
)

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "leaf,base,contract,group",
    [
        (Decision, DecisionBase, IDecision, "swarmauri.decisions"),
        (
            DecisionObservation,
            DecisionObservationBase,
            IDecisionObservation,
            "swarmauri.decision_observations",
        ),
        (
            PendingInteraction,
            PendingInteractionBase,
            IPendingInteraction,
            "swarmauri.pending_interactions",
        ),
    ],
)
def test_ownership(leaf, base, contract, group):
    assert inspect.isabstract(contract)
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    (entry,) = distribution(
        "swarmauri_decisionrecords_default"
    ).entry_points.select(group=group, name=leaf.__name__)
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
