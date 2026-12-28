"""Concrete base representation of model capabilities."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from pydantic import ConfigDict, Field
from swarmauri_core.models.IModelCapabilities import IModelCapabilities


@ComponentBase.register_model()
class ModelCapabilitiesBase(IModelCapabilities, ComponentBase):
    resource: str = Field(
        default=ResourceTypes.MODEL_CAPABILITIES.value, frozen=True
    )
    type: Literal["ModelCapabilitiesBase"] = "ModelCapabilitiesBase"
    input_modalities: frozenset[str] = Field(default_factory=frozenset)
    output_modalities: frozenset[str] = Field(default_factory=frozenset)
    features: frozenset[str] = Field(default_factory=frozenset)

    model_config = ConfigDict(frozen=True)

    def supports(self, feature: str) -> bool:
        return feature in self.features
