"""Common provider authentication settings."""

from collections.abc import Mapping
from typing import Annotated, Literal
from swarmauri_base._component_metadata import resource_aliases

from pydantic import Field, SecretStr
from swarmauri_core.model_providers.IProviderAuth import IProviderAuth

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class ProviderAuthBase(IProviderAuth, ComponentBase):
    api_key: SecretStr | None = Field(default=None, exclude=True)
    token: SecretStr | None = Field(default=None, exclude=True)
    resource: Annotated[
        Literal["ProviderAuth"],
        resource_aliases(
            ResourceTypes.PROVIDER_AUTH.value,
            ResourceTypes.MODEL_PROVIDER.value,
        ),
    ] = Field(default=ResourceTypes.PROVIDER_AUTH.value, frozen=True)
    type: Literal["ProviderAuthBase"] = "ProviderAuthBase"

    def apply(self, headers: Mapping[str, str]) -> Mapping[str, str]:
        """Return unchanged headers when a provider needs no header auth."""
        return dict(headers)

    def apply_query(self, query: Mapping[str, str]) -> Mapping[str, str]:
        """Return unchanged query values when no query auth is needed."""
        return dict(query)
