from typing import Any
from swarmauri_core.browsers import IBrowserPage


class BrowserPageBase(IBrowserPage):
    """Dispatch only actions supported by this provider."""

    actions: frozenset[str] = frozenset({"navigate"})

    async def perform(self, action: str, **arguments: Any) -> Any:
        if action not in self.actions:
            raise NotImplementedError(action)
        return await getattr(self, action)(**arguments)
