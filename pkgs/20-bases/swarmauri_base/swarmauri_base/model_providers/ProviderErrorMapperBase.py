"""Default provider error mapping behavior."""

from pydantic import Field
from typing import Any, Literal

from swarmauri_core.model_providers.IProviderErrorMapper import (
    IProviderErrorMapper,
)

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class ProviderErrorMapperBase(IProviderErrorMapper, ComponentBase):
    resource: str = Field(
        default=ResourceTypes.PROVIDER_ERROR_MAPPER.value, frozen=True
    )
    type: Literal["ProviderErrorMapperBase"] = "ProviderErrorMapperBase"

    def map_error(self, error: BaseException | Any) -> BaseException:
        if isinstance(error, BaseException):
            return error
        return RuntimeError(str(error))
