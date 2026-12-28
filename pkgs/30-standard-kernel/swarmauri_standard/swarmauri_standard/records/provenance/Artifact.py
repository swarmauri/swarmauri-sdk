from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.provenance.ArtifactBase import ArtifactBase


@ComponentBase.register_type(ArtifactBase, "Artifact")
class Artifact(ArtifactBase):
    """Default Artifact implementation."""

    type: Literal["Artifact"] = "Artifact"
