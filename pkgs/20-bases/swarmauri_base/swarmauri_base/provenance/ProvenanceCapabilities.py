from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.provenance.ProvenanceCapabilitiesBase import (
    ProvenanceCapabilitiesBase,
)


@ComponentBase.register_type(
    ProvenanceCapabilitiesBase, "ProvenanceCapabilities"
)
class ProvenanceCapabilities(ProvenanceCapabilitiesBase):
    """Default ProvenanceCapabilities implementation."""

    type: Literal["ProvenanceCapabilities"] = "ProvenanceCapabilities"
