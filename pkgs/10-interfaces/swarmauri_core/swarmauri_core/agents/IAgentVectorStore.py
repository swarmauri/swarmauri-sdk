from abc import ABC, abstractmethod

from swarmauri_core.vector_stores.IVectorStore import IVectorStore


class IAgentVectorStore(ABC):
    vector_store: IVectorStore

    @abstractmethod
    def get_vector_store(self) -> IVectorStore:
        pass
