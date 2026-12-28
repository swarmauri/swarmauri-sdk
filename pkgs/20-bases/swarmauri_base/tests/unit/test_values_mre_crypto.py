"""Check ownership, registration and domain-only reconstruction."""

from importlib.metadata import distribution

import pytest
from swarmauri_core import mre_crypto as contracts

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.mre_crypto import MultiRecipientEnvelope, RecipientInfo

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
    leaf = type(item)
    assert isinstance(item, contract)
    assert not issubclass(leaf, ComponentBase)
    assert not distribution("swarmauri-base").entry_points.select(group=group)
    payload = item.to_payload()
    assert set(payload) == set(contract.__annotations__)
    assert leaf(**payload) == item == item.revised()
    with pytest.raises(ValueError):
        item.type = "other"
