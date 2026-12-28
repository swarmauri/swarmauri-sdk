from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.provenance.SignedArtifactBase import SignedArtifactBase


@ComponentBase.register_type(SignedArtifactBase, "SignedArtifact")
class SignedArtifact(SignedArtifactBase):
    """Default SignedArtifact implementation."""

    type: Literal["SignedArtifact"] = "SignedArtifact"
