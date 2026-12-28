"""Check ownership, registration and domain-only reconstruction."""

from importlib.metadata import distribution

import pytest
from swarmauri_core import transports as contracts

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.transports import TransportCapabilities
from swarmauri_base.transports.enums import (
    AddressScheme,
    Cast,
    Feature,
    IOModel,
    Protocol,
    SecurityMode,
)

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
