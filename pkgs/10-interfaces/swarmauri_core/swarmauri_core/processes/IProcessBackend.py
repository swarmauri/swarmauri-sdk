from abc import ABC, abstractmethod
from .IProcessRequest import IProcessRequest as IProcessRequest
from .IProcessHandle import IProcessHandle as IProcessHandle
from .IProcessEvent import IProcessEvent as IProcessEvent
from .IProcessOutput import IProcessOutput as IProcessOutput


class IProcessBackend(ABC):
    """Run a process and interact with it by handle."""

    @abstractmethod
    def start(self, request: IProcessRequest) -> IProcessHandle:
        pass

    @abstractmethod
    def read(
        self, handle: IProcessHandle, *, after: int = 0, wait: float = 0
    ) -> IProcessOutput:
        pass

    @abstractmethod
    def write_stdin(
        self, handle: IProcessHandle, data: bytes, *, close: bool = False
    ) -> None:
        pass

    @abstractmethod
    def cancel(self, handle: IProcessHandle) -> bool:
        pass

    @abstractmethod
    def release(self, handle: IProcessHandle) -> None:
        pass
