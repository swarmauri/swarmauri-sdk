from abc import ABC, abstractmethod

from swarmauri_core.credential_use import (
    CredentialRequest,
    CredentialUseResult,
    VaultStatus,
)


class IVault(ABC):
    @abstractmethod
    async def status(self, request: CredentialRequest) -> VaultStatus:
        pass

    @abstractmethod
    async def request_unlock(
        self, request: CredentialRequest
    ) -> CredentialUseResult:
        pass

    @abstractmethod
    async def lock(self, request: CredentialRequest) -> CredentialUseResult:
        pass

    @abstractmethod
    async def verify(self, request: CredentialRequest) -> CredentialUseResult:
        pass
