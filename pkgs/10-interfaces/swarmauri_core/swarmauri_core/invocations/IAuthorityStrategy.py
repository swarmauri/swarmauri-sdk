"""IAuthorityStrategy contract."""

from abc import ABC, abstractmethod
from typing import ClassVar, Literal

from .IInvocationRequest import IInvocationRequest
from .IInvocationContext import IInvocationContext


class IAuthorityStrategy(ABC):
    """Define the interchangeable AuthorityStrategy contract."""

    # Implementations opt into a mode. Unknown modes fail closed.
    authority_kind: ClassVar[Literal["delegated", "workload"] | None] = None

    @abstractmethod
    async def credential(
        self,
        request: IInvocationRequest,
        context: IInvocationContext,
        audience: str,
    ) -> str: ...
