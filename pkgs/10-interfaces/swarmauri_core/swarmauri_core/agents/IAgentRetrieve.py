from abc import ABC, abstractmethod

from swarmauri_core.documents.IDocument import IDocument


class IAgentRetrieve(ABC):
    last_retrieved: list[IDocument]

    @abstractmethod
    def get_last_retrieved(self) -> list[IDocument]:
        pass
