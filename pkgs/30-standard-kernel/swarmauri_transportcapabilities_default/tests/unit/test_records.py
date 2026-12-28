"""Check ownership, registration and domain-only reconstruction."""

import inspect
from importlib.metadata import distribution
import pytest
from swarmauri_core import transports as contracts
from swarmauri_base import transports as bases
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.transports.enums import (
    Protocol,
    IOModel,
    Cast,
    Feature,
    SecurityMode,
    AddressScheme,
)
from swarmauri_transportcapabilities_default import TransportCapabilities


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,group,item",
    [
        (
            "TransportCapabilities",
            "swarmauri.transport_capabilities",
            TransportCapabilities(
                frozenset({Protocol.UDP}),
                IOModel.DATAGRAM,
                frozenset({Cast.UNICAST}),
                frozenset({Feature.RELIABLE}),
                SecurityMode.NONE,
                frozenset({AddressScheme.UDP}),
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
    (entry,) = distribution(
        "swarmauri_transportcapabilities_default"
    ).entry_points.select(group=group, name=name)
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


def test_transport_capabilities_fields_roundtrip() -> None:
    """Creating a capability set preserves enumerated values."""

    capabilities = TransportCapabilities(
        protocols=frozenset({Protocol.UDP}),
        io=IOModel.DATAGRAM,
        casts=frozenset({Cast.UNICAST}),
        features=frozenset({Feature.RELIABLE}),
        security=SecurityMode.NONE,
        schemes=frozenset({AddressScheme.UDP}),
    )

    assert capabilities.protocols == frozenset({Protocol.UDP})
    assert capabilities.io is IOModel.DATAGRAM
    assert capabilities.casts == frozenset({Cast.UNICAST})
    assert capabilities.features == frozenset({Feature.RELIABLE})
    assert capabilities.security is SecurityMode.NONE
    assert capabilities.schemes == frozenset({AddressScheme.UDP})
