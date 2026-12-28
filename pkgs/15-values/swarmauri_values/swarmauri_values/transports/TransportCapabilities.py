"""Advertised properties for a transport implementation."""

from typing import Self

from pydantic import BaseModel, ConfigDict
from swarmauri_core.transports import ITransportCapabilities

from swarmauri_values._record_fields import bind_fields, identity
from swarmauri_values.transports.enums import (
    AddressScheme,
    Cast,
    Feature,
    IOModel,
    Protocol,
    SecurityMode,
)


class TransportCapabilities(ITransportCapabilities, BaseModel):
    """Advertised properties for a transport implementation."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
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
