"""IAuthorityStrategy contract."""

from abc import ABC, abstractmethod
from typing import ClassVar, Literal

from .models import InvocationRequest, InvocationContext


class IAuthorityStrategy(ABC):
    """Define the interchangeable AuthorityStrategy contract."""

    authority_kind: ClassVar[Literal["delegated", "workload"] | None] = None

    @abstractmethod
    async def credential(
        self,
        request: InvocationRequest,
        context: InvocationContext,
        audience: str,
    ) -> str: ...
