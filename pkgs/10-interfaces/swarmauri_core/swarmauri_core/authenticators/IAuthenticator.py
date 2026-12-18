from abc import ABC, abstractmethod

from swarmauri_core.credential_use import (
    CredentialRequest,
    CredentialUseResult,
)


class IAuthenticator(ABC):
    @abstractmethod
    async def authenticate(
        self, request: CredentialRequest
    ) -> CredentialUseResult:
        pass
