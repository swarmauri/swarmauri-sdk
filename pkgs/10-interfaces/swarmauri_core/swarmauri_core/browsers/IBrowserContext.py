from abc import ABC, abstractmethod
from .IBrowserPage import IBrowserPage


class IBrowserContext(ABC):
    @abstractmethod
    async def new_page(self) -> IBrowserPage:
        pass

    @abstractmethod
    async def close(self) -> None:
        pass
