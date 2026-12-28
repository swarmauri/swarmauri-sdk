from typing import Any, ClassVar, Literal
from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_core.browsers import IBrowserPage


@ComponentBase.register_model()
class BrowserPageBase(IBrowserPage, ComponentBase):
    """Dispatch only actions supported by this provider."""

    resource: str = Field(
        default=ResourceTypes.BROWSER_PAGE.value, frozen=True
    )
    type: Literal["BrowserPageBase"] = "BrowserPageBase"
    actions: ClassVar[frozenset[str]] = frozenset({"navigate"})

    async def perform(self, action: str, **arguments: Any) -> Any:
        if action not in self.actions:
            raise NotImplementedError(action)
        return await getattr(self, action)(**arguments)
