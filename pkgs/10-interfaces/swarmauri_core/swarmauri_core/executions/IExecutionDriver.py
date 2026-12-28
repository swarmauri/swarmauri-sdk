"""IExecutionDriver contract."""

from abc import ABC, abstractmethod

from .IDriverStep import IDriverStep
from .IExecutionCapabilities import IExecutionCapabilities
from .IExecutionSnapshot import IExecutionSnapshot


class IExecutionDriver(ABC):
    """Define the interchangeable ExecutionDriver contract."""

    @abstractmethod
    def supports(self) -> IExecutionCapabilities: ...

    @abstractmethod
    async def step(self, snapshot: IExecutionSnapshot) -> IDriverStep: ...
