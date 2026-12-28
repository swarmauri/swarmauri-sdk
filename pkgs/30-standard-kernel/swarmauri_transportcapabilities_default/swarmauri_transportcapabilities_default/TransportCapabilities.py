"""Advertised properties for a transport implementation."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.transports import TransportCapabilitiesBase


@ComponentBase.register_type(
    TransportCapabilitiesBase, "TransportCapabilities"
)
class TransportCapabilities(TransportCapabilitiesBase):
    """Advertised properties for a transport implementation."""

    type: Literal["TransportCapabilities"] = "TransportCapabilities"
