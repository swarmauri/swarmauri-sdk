from abc import ABC, abstractmethod
from typing import Any


class IToolInvocation(ABC):
    @abstractmethod
    async def call_tool(
        self, reference: str, arguments: dict[str, Any]
    ) -> Any:
        pass
