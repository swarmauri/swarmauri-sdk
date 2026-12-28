"""Check ownership, registration and domain-only reconstruction."""

import inspect
from importlib.metadata import distribution
import pytest
from swarmauri_core import key_providers as contracts
from swarmauri_base import key_providers as bases
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.key_providers.enums import KeyClass, KeyAlg
from swarmauri_base.crypto.enums import KeyUse, ExportPolicy
from swarmauri_keyspec_default import KeySpec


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
    base = getattr(bases, name + "Base")
    leaf = type(item)
    assert inspect.isabstract(contract)
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    (entry,) = distribution("swarmauri_keyspec_default").entry_points.select(
        group=group, name=name
    )
    assert entry.load() is leaf
    registration = ComponentBase._registry[base.__name__]
    assert registration["model_cls"] is base
    assert registration["subtypes"][name] is leaf
    assert item.resource == item.type == name
    payload = item.to_payload()
    assert set(payload) == {
        ("type" if key == "key_type" else key)
        for key in contract.__annotations__
    }
    assert leaf(**payload) == item == item.revised()
    with pytest.raises(ValueError):
        item.type = "other"
