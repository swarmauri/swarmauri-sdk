"""ITaskManager contract."""

from abc import ABC, abstractmethod

from .ITaskRecord import ITaskRecord
from swarmauri_core.permissions import IPermission


class ITaskManager(ABC):
    """Define the interchangeable TaskManager contract."""

    @abstractmethod
    def start(
        self,
        subject: str,
        tenant: str,
        permissions: tuple[IPermission, ...],
        expires_at: int,
    ) -> ITaskRecord: ...

    @abstractmethod
    def pause(self, task_id: str) -> ITaskRecord: ...

    @abstractmethod
    def resume(self, task_id: str) -> ITaskRecord: ...

    @abstractmethod
    def stop(self, task_id: str) -> ITaskRecord: ...
