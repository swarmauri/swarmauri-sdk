from abc import ABC, abstractmethod

from swarmauri_core.credential_use import (
    ICredentialRequest,
    ICredentialUseResult,
    IVaultStatus,
)


class IVault(ABC):
    @abstractmethod
    async def status(self, request: ICredentialRequest) -> IVaultStatus:
        pass

    @abstractmethod
    async def request_unlock(
        self, request: ICredentialRequest
    ) -> ICredentialUseResult:
        pass

    @abstractmethod
    async def lock(self, request: ICredentialRequest) -> ICredentialUseResult:
        pass

    @abstractmethod
    async def verify(
        self, request: ICredentialRequest
    ) -> ICredentialUseResult:
        pass
