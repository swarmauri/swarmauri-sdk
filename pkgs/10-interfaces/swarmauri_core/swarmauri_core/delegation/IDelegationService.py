"""IDelegationService contract."""

from abc import ABC, abstractmethod

from .IGrant import IGrant
from .IDelegatedCredential import IDelegatedCredential
from swarmauri_core.permissions import IPermission


class IDelegationService(ABC):
    """Define the interchangeable DelegationService contract."""

    @abstractmethod
    def root(
        self,
        task_id: str,
        holder: str,
        permissions: tuple[IPermission, ...],
        remaining_depth: int = 3,
    ) -> IGrant: ...

    @abstractmethod
    def delegate(
        self,
        parent_id: str,
        actor: str,
        recipient: str,
        permissions: tuple[IPermission, ...],
    ) -> IGrant: ...

    @abstractmethod
    def validate(
        self, grant_id: str, holder: str, permission: IPermission
    ) -> IGrant: ...

    @abstractmethod
    def revoke(self, grant_id: str) -> IGrant: ...

    @abstractmethod
    async def credential(
        self, grant_id: str, actor: str, audience: str, permission: IPermission
    ) -> IDelegatedCredential: ...

    @abstractmethod
    async def verify(
        self, token: str, audience: str, permission: IPermission
    ) -> IGrant: ...
