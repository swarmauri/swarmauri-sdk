"""A provider-owned browser context with component identity."""

from typing import Literal
from pydantic import Field
from swarmauri_core.browsers import IBrowserContext
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class BrowserContextBase(IBrowserContext, ComponentBase):
    resource: str = Field(
        default=ResourceTypes.BROWSER_CONTEXT.value, frozen=True
    )
    type: Literal["BrowserContextBase"] = "BrowserContextBase"
