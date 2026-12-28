from abc import ABC, abstractmethod

from swarmauri_core.credential_use import ICredentialRef, ICredentialRequest


class ICredentialProvider(ABC):
    @abstractmethod
    async def list_candidates(
        self, request: ICredentialRequest
    ) -> tuple[ICredentialRef, ...]:
        pass

    @abstractmethod
    async def resolve(self, request: ICredentialRequest) -> ICredentialRef:
        pass
