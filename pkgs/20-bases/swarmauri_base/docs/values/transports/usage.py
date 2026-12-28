from swarmauri_base.transports import TransportCapabilities
from swarmauri_base.transports.enums import (
    AddressScheme,
    Cast,
    Feature,
    IOModel,
    Protocol,
    SecurityMode,
)

item = TransportCapabilities(
    frozenset({Protocol.UDP}),
    IOModel.DATAGRAM,
    frozenset({Cast.UNICAST}),
    frozenset({Feature.RELIABLE}),
    SecurityMode.NONE,
    frozenset({AddressScheme.UDP}),
)
assert Protocol.UDP in item.protocols
assert type(item)(**item.to_payload()) == item
