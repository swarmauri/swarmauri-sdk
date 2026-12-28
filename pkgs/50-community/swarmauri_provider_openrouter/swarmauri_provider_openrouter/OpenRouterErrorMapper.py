from swarmauri_base.ComponentBase import ComponentBase
from typing import Any, Literal

from swarmauri_base.model_providers.ProviderErrorMapperBase import (
    ProviderErrorMapperBase,
)


@ComponentBase.register_type(ProviderErrorMapperBase, "OpenRouterErrorMapper")
class OpenRouterErrorMapper(ProviderErrorMapperBase):
    type: Literal["OpenRouterErrorMapper"] = "OpenRouterErrorMapper"

    def map_error(self, error: BaseException | Any) -> BaseException:
        return RuntimeError(f"OpenRouter provider error: {error}")
