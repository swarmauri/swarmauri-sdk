from abc import ABC, abstractmethod


class IDocument(ABC):
    content: str
    metadata: dict

    @abstractmethod
    def get_content(self) -> str:
        pass
