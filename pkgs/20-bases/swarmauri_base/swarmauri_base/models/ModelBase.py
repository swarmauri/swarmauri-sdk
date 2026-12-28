"""Common base for model resources."""

from swarmauri_base.DynamicBase import FullUnion
from typing import Literal

from pydantic import ConfigDict, Field, SecretStr
from swarmauri_core.models.IModel import IModel

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.guardrails.GuardrailMixin import GuardrailMixin
from swarmauri_base.model_providers.ModelProviderBase import ModelProviderBase

from .ModelCapabilities import ModelCapabilities


@ComponentBase.register_model()
class ModelBase(GuardrailMixin, IModel, ComponentBase):
    name: str = ""
    provider: FullUnion[ModelProviderBase] | None = None
    capabilities: ModelCapabilities
    api_key: SecretStr | None = Field(default=None, exclude=True)
    timeout: float = Field(default=600.0, gt=0)
    max_retries: int = Field(default=3, ge=0)
    retry_delay: float = Field(default=2.0, ge=0)
    _guard_operations = {
        "predict": "predict",
        "apredict": "apredict",
        "batch": "batch",
        "abatch": "abatch",
        "stream": "stream",
        "astream": "astream",
    }
    resource: str = Field(default=ResourceTypes.MODEL.value, frozen=True)
    type: Literal["ModelBase"] = "ModelBase"
    model_config = ConfigDict(extra="allow", arbitrary_types_allowed=True)

    def get_capabilities(self) -> ModelCapabilities:
        return self.capabilities
