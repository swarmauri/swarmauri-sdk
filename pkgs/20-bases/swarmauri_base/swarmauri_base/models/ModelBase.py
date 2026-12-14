"""Common base for model resources."""

from typing import Literal

from pydantic import ConfigDict, Field, SecretStr
from swarmauri_core.guardrails import IGuardrail
from swarmauri_core.models.IModel import IModel

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.model_providers.ModelProviderBase import ModelProviderBase

from .GuardedModel import GuardedModel
from .ModelCapabilitiesBase import ModelCapabilitiesBase


@ComponentBase.register_model()
class ModelBase(IModel, ComponentBase):
    name: str = ""
    provider: ModelProviderBase | None = None
    capabilities: ModelCapabilitiesBase = Field(
        default_factory=ModelCapabilitiesBase
    )
    api_key: SecretStr | None = Field(default=None, exclude=True)
    timeout: float = Field(default=600.0, gt=0)
    max_retries: int = Field(default=3, ge=0)
    retry_delay: float = Field(default=2.0, ge=0)
    resource: str = Field(default=ResourceTypes.MODEL.value, frozen=True)
    type: Literal["ModelBase"] = "ModelBase"
    model_config = ConfigDict(extra="allow", arbitrary_types_allowed=True)

    def with_guardrail(
        self,
        guardrail: IGuardrail,
        *,
        output_guardrail: IGuardrail | None = None,
    ) -> GuardedModel:
        """Return a guarded adapter without changing this provider instance."""
        return GuardedModel(self, guardrail, output_guardrail=output_guardrail)
