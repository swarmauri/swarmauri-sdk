"""Describe input and output modalities and supported features."""

from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.models.ModelCapabilitiesBase import ModelCapabilitiesBase


@ComponentBase.register_type(ModelCapabilitiesBase, "ModelCapabilities")
class ModelCapabilities(ModelCapabilitiesBase):
    """Describe input and output modalities and supported features."""

    type: Literal["ModelCapabilities"] = "ModelCapabilities"
