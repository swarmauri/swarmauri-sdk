from abc import ABC, abstractmethod

from swarmauri_core.credential_use import (
    ICredentialRequest,
    ICredentialUseResult,
)


class ICredentialBroker(ABC):
    @abstractmethod
    async def authorize(
        self, request: ICredentialRequest
    ) -> ICredentialUseResult:
        pass

    @abstractmethod
    async def invoke(
        self, request: ICredentialRequest
    ) -> ICredentialUseResult:
        pass

    @abstractmethod
    async def cancel(
        self, request: ICredentialRequest
    ) -> ICredentialUseResult:
        pass

    @abstractmethod
    async def session_status(
        self, request: ICredentialRequest
    ) -> ICredentialUseResult:
        pass

    @abstractmethod
    async def revoke(
        self, request: ICredentialRequest
    ) -> ICredentialUseResult:
        pass
