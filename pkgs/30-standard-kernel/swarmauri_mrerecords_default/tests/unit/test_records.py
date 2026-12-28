"""Check ownership, registration and domain-only reconstruction."""

import inspect
from importlib.metadata import distribution
import pytest
from swarmauri_core import mre_crypto as contracts
from swarmauri_base import mre_crypto as bases
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_mrerecords_default import RecipientInfo, MultiRecipientEnvelope


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,group,item",
    [
        (
            "RecipientInfo",
            "swarmauri.recipient_infos",
            RecipientInfo("recipient", 1, "example", b"wrapped"),
        ),
        (
            "MultiRecipientEnvelope",
            "swarmauri.multi_recipient_envelopes",
            MultiRecipientEnvelope(
                "example",
                b"nonce",
                b"data",
                b"tag",
                (RecipientInfo("recipient", 1, "example", b"wrapped"),),
            ),
        ),
    ],
)
def test_record(name, group, item):
    contract = getattr(contracts, "I" + name)
    base = getattr(bases, name + "Base")
    leaf = type(item)
    assert inspect.isabstract(contract)
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    (entry,) = distribution(
        "swarmauri_mrerecords_default"
    ).entry_points.select(group=group, name=name)
    assert entry.load() is leaf
    registration = ComponentBase._registry[base.__name__]
    assert registration["model_cls"] is base
    assert registration["subtypes"][name] is leaf
    assert item.resource == item.type == name
    payload = item.to_payload()
    assert set(payload) == set(contract.__annotations__)
    assert leaf(**payload) == item == item.revised()
    with pytest.raises(ValueError):
        item.type = "other"
