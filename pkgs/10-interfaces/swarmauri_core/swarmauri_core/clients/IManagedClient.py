from abc import ABC, abstractmethod


class IManagedClient(ABC):
    @abstractmethod
    async def close(self) -> None:
        pass
