from abc import ABC, abstractmethod


class IBrowserLocator(ABC):
    @abstractmethod
    async def click(self) -> None:
        pass

    @abstractmethod
    async def fill(self, value: str) -> None:
        pass
