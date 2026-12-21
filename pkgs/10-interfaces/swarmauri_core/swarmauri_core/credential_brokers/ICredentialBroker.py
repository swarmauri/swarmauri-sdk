from abc import ABC, abstractmethod

from swarmauri_core.credential_use import (
    CredentialRequest,
    CredentialUseResult,
)


class ICredentialBroker(ABC):
    @abstractmethod
    async def authorize(
        self, request: CredentialRequest
    ) -> CredentialUseResult:
        pass

    @abstractmethod
    async def invoke(self, request: CredentialRequest) -> CredentialUseResult:
        pass

    @abstractmethod
    async def cancel(self, request: CredentialRequest) -> CredentialUseResult:
        pass

    @abstractmethod
    async def session_status(
        self, request: CredentialRequest
    ) -> CredentialUseResult:
        pass

    @abstractmethod
    async def revoke(self, request: CredentialRequest) -> CredentialUseResult:
        pass
