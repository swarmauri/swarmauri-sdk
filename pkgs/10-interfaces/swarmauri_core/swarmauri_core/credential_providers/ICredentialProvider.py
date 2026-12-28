from abc import ABC, abstractmethod

from swarmauri_core.credential_use import (
    CredentialRef,
    CredentialRequest,
)


class ICredentialProvider(ABC):
    @abstractmethod
    async def list_candidates(
        self, request: CredentialRequest
    ) -> tuple[CredentialRef, ...]:
        pass

    @abstractmethod
    async def resolve(self, request: CredentialRequest) -> CredentialRef:
        pass
