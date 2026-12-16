from abc import ABC, abstractmethod


class IBrowserDownload(ABC):
    @abstractmethod
    async def save_as(self, path: str) -> None:
        pass
