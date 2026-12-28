from abc import ABC, abstractmethod

from swarmauri_core.credential_use import (
    ICredentialRequest,
    ICredentialUseResult,
)


class IAuthenticator(ABC):
    @abstractmethod
    async def authenticate(
        self, request: ICredentialRequest
    ) -> ICredentialUseResult:
        pass
