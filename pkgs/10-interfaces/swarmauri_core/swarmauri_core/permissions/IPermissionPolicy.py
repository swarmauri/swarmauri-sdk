"""IPermissionPolicy contract."""

from abc import ABC, abstractmethod

from .IAuthorizationDecision import IAuthorizationDecision
from .IPermission import IPermission


class IPermissionPolicy(ABC):
    """Define the interchangeable PermissionPolicy contract."""

    @abstractmethod
    def authorize(
        self, available: tuple[IPermission, ...], requested: IPermission
    ) -> IAuthorizationDecision: ...

    @abstractmethod
    def attenuate(
        self,
        available: tuple[IPermission, ...],
        requested: tuple[IPermission, ...],
    ) -> tuple[IPermission, ...]: ...
