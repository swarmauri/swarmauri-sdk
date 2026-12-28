"""IInvoker contract."""

from abc import ABC, abstractmethod

from .IInvocationRequest import IInvocationRequest
from .IInvocationContext import IInvocationContext
from .IInvocationResult import IInvocationResult


class IInvoker(ABC):
    """Define the interchangeable Invoker contract."""

    @abstractmethod
    async def invoke(
        self, request: IInvocationRequest, context: IInvocationContext
    ) -> IInvocationResult: ...
