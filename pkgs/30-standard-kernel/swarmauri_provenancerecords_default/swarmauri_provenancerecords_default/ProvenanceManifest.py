from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.provenance.ProvenanceManifestBase import (
    ProvenanceManifestBase,
)


@ComponentBase.register_type(ProvenanceManifestBase, "ProvenanceManifest")
class ProvenanceManifest(ProvenanceManifestBase):
    """Default ProvenanceManifest implementation."""

    type: Literal["ProvenanceManifest"] = "ProvenanceManifest"
