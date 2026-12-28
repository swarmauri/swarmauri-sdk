"""IExecutionController contract."""

from abc import ABC, abstractmethod

from .IExecutionSnapshot import IExecutionSnapshot


class IExecutionController(ABC):
    """Define the interchangeable ExecutionController contract."""

    @abstractmethod
    def start(
        self,
        task_id: str,
        driver: str,
        state: dict | None = None,
        parent_id: str | None = None,
    ) -> IExecutionSnapshot: ...

    @abstractmethod
    def get(self, execution_id: str) -> IExecutionSnapshot: ...

    @abstractmethod
    async def advance(self, execution_id: str) -> IExecutionSnapshot: ...

    @abstractmethod
    def pause(self, execution_id: str) -> IExecutionSnapshot: ...

    @abstractmethod
    def resume(self, execution_id: str) -> IExecutionSnapshot: ...

    @abstractmethod
    def stop(self, execution_id: str) -> IExecutionSnapshot: ...
