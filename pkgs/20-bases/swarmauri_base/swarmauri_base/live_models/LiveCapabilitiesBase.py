"""Concrete live-model capabilities."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from pydantic import Field
from swarmauri_core.live_models.ILiveCapabilities import ILiveCapabilities

from swarmauri_base.models.ModelCapabilitiesBase import ModelCapabilitiesBase


@ComponentBase.register_model()
class LiveCapabilitiesBase(ILiveCapabilities, ModelCapabilitiesBase):
    resource: str = Field(
        default=ResourceTypes.LIVE_CAPABILITIES.value, frozen=True
    )
    type: Literal["LiveCapabilitiesBase"] = "LiveCapabilitiesBase"
    session_features: frozenset[str] = Field(default_factory=frozenset)

    def supports(self, feature: str) -> bool:
        return feature in self.features or feature in self.session_features
