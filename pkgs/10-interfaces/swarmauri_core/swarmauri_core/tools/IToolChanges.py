from abc import ABC, abstractmethod


class IToolChanges(ABC):
    @abstractmethod
    async def changed(self) -> bool:
        pass
