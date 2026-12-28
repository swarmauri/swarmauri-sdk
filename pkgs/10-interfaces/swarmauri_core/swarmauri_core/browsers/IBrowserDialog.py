from abc import ABC, abstractmethod


class IBrowserDialog(ABC):
    @abstractmethod
    async def accept(self) -> None:
        pass

    @abstractmethod
    async def dismiss(self) -> None:
        pass
