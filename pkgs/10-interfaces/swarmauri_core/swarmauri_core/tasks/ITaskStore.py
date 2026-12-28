"""ITaskStore contract."""

from abc import ABC, abstractmethod

from .ITaskRecord import ITaskRecord


class ITaskStore(ABC):
    """Define the interchangeable TaskStore contract."""

    @abstractmethod
    def create(self, task: ITaskRecord) -> None: ...

    @abstractmethod
    def load(self, task_id: str) -> ITaskRecord: ...

    @abstractmethod
    def save(self, task: ITaskRecord) -> ITaskRecord: ...
