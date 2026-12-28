"""Advertised properties for a transport implementation."""

from swarmauri_core.transports.vocabulary import (
    IAddressSchemeValue,
    ICastValue,
    IFeatureValue,
    IIOModelValue,
    IProtocolValue,
    ISecurityModeValue,
)
from abc import ABC, abstractmethod
from typing import Self


class ITransportCapabilities(ABC):
    """Advertised properties for a transport implementation."""

    protocols: frozenset[IProtocolValue]
    io: IIOModelValue
    casts: frozenset[ICastValue]
    features: frozenset[IFeatureValue]
    security: ISecurityModeValue
    schemes: frozenset[IAddressSchemeValue]

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
