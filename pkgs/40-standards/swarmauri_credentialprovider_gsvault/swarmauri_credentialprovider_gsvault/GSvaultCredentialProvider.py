from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.credential_providers import CredentialProviderBase
from swarmauri_core.credential_use import (
    CredentialRef,
)


@ComponentBase.register_model()
class GSvaultCredentialProvider(CredentialProviderBase):
    type: Literal["GSvaultCredentialProvider"] = "GSvaultCredentialProvider"

    async def list_candidates(self, request):
        return tuple(
            CredentialRef(r.ident, r.revision)
            for r in self.client.candidates(
                request.caller,
                request.target.tenant,
                request.target.origin,
                request.action,
                request.scopes,
            )
        )

    async def resolve(self, request):
        candidates = await self.list_candidates(request)
        if request.reference is not None:
            if request.reference in candidates:
                return request.reference
            raise PermissionError("stale or unknown reference")
        if len(candidates) != 1:
            raise LookupError("explicit selection required")
        return candidates[0]
