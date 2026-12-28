from abc import ABC, abstractmethod
from .discovery import IToolDefinition


class IToolDiscovery(ABC):
    @abstractmethod
    async def list_tools(self) -> list[IToolDefinition]:
        pass
