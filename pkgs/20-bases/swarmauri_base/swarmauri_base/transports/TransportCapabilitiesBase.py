"""Advertised properties for a transport implementation."""

from typing import Literal, Self
from swarmauri_base.transports.enums import (
    Protocol,
    IOModel,
    Cast,
    Feature,
    SecurityMode,
    AddressScheme,
)
from pydantic import ConfigDict
from swarmauri_core.transports import ITransportCapabilities
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class TransportCapabilitiesBase(ITransportCapabilities, ComponentBase):
    """Advertised properties for a transport implementation."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["TransportCapabilitiesBase"] = "TransportCapabilitiesBase"
    resource: Literal["TransportCapabilities"] = (
        ResourceTypes.TRANSPORT_CAPABILITIES.value
    )
    protocols: frozenset[Protocol]
    io: IOModel
    casts: frozenset[Cast]
    features: frozenset[Feature]
    security: SecurityMode
    schemes: frozenset[AddressScheme]

    def __init__(self, *args, **data):
        bind_fields(ITransportCapabilities, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "protocols": self.protocols,
            "io": self.io,
            "casts": self.casts,
            "features": self.features,
            "security": self.security,
            "schemes": self.schemes,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ITransportCapabilities, self
        ) == identity(ITransportCapabilities, other)

    def __hash__(self):
        return hash(identity(ITransportCapabilities, self))
