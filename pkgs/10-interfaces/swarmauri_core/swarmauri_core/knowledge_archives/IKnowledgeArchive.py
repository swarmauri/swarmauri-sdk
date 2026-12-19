from abc import ABC, abstractmethod
from typing import Any


class IKnowledgeArchive(ABC):
    @abstractmethod
    def record(self, identity: str, observation: Any) -> None:
        pass

    @abstractmethod
    def snapshot(self) -> dict[str, Any]:
        pass
