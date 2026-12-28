"""Check ownership, registration and domain-only reconstruction."""

from importlib.metadata import distribution

import pytest
from swarmauri_core import key_providers as contracts

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto.enums import ExportPolicy, KeyUse
from swarmauri_base.key_providers import KeySpec
from swarmauri_base.key_providers.enums import KeyAlg, KeyClass

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,group,item",
    [
        (
            "KeySpec",
            "swarmauri.key_specs",
            KeySpec(
                KeyClass.asymmetric,
                KeyAlg.ED25519,
                (KeyUse.SIGN,),
                ExportPolicy.PUBLIC_ONLY,
            ),
        )
    ],
)
def test_record(name, group, item):
    contract = getattr(contracts, "I" + name)
    leaf = type(item)
    assert isinstance(item, contract)
    assert not issubclass(leaf, ComponentBase)
    assert not distribution("swarmauri-base").entry_points.select(group=group)
    payload = item.to_payload()
    assert set(payload) == {
        ("type" if key == "key_type" else key)
        for key in contract.__annotations__
    }
    assert leaf(**payload) == item == item.revised()
    with pytest.raises(ValueError):
        item.type = "other"
