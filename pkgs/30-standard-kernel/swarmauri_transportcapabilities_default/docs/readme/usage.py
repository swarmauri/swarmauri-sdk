from swarmauri_base.transports.enums import (
    Protocol,
    IOModel,
    Cast,
    Feature,
    SecurityMode,
    AddressScheme,
)
from swarmauri_transportcapabilities_default import TransportCapabilities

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
