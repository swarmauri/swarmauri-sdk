from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field
from swarmauri_core.tokens import ITokenService

from swarmauri_base._component_metadata import resource_aliases
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class TokenServiceBase(ITokenService, ComponentBase):
    """Base class for token services."""

    resource: Annotated[
        str, resource_aliases(ResourceTypes.TOKEN_SERVICE.value, "Crypto")
    ] = Field(default=ResourceTypes.TOKEN_SERVICE.value, frozen=True)
    type: Literal["TokenServiceBase"] = "TokenServiceBase"
