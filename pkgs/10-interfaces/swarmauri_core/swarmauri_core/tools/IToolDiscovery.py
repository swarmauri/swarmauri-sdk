from abc import ABC, abstractmethod
from .discovery import ToolDefinition


class IToolDiscovery(ABC):
    @abstractmethod
    async def list_tools(self) -> list[ToolDefinition]:
        pass
